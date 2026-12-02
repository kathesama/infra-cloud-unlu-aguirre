"""Exercise the real PostgreSQL commit and rollback boundaries with synthetic ports."""
from __future__ import annotations

import json
from datetime import timedelta
import os
from pathlib import Path
from threading import Event
from types import SimpleNamespace
import secrets
import subprocess
import sys
import time
from uuid import uuid4

from fastapi.testclient import TestClient
import psycopg
import pytest

SERVICE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SERVICE / "src"))
from cdke.api import server  # noqa: E402
from cdke.api.main import create_app  # noqa: E402
from cdke.api.server import compose_predict  # noqa: E402
from cdke.corpus.ckan import CkanClient  # noqa: E402
from cdke.gateway.client import GatewayUnavailable  # noqa: E402
from cdke.retrieval.budget import MODEL_ALIASES, PromptBudget  # noqa: E402


@pytest.fixture
def pg():
    name = "cdke-dei6-fixture-" + uuid4().hex[:12]
    password = secrets.token_hex(24)
    image = "pgvector/pgvector@sha256:484e838076e04939d27d3e176e91c86eea96236126023be8d3059761122e579f"
    subprocess.run(
        ["docker", "run", "--detach", "--name", name, "--publish", "127.0.0.1::5432",
         "--tmpfs", "/var/lib/postgresql/data", "--env", "POSTGRES_PASSWORD",
         "--env", "POSTGRES_DB=fixture", image],
        env=dict(os.environ, POSTGRES_PASSWORD=password), capture_output=True, check=True, timeout=90,
    )
    try:
        ip, port = subprocess.check_output(["docker", "port", name, "5432/tcp"], text=True).strip().rsplit(":", 1)
        assert ip == "127.0.0.1"

        def connect(role=None):
            return psycopg.connect(host=ip, port=port, user="postgres", password=password,
                                   dbname="fixture", connect_timeout=2, options=f"-c role={role}" if role else None)

        for _ in range(30):
            try:
                with connect() as conn:
                    for script in sorted((SERVICE / "db" / "migrations").glob("*.sql")):
                        conn.execute(script.read_text(encoding="utf-8"))
                break
            except psycopg.OperationalError:
                time.sleep(0.5)
        else:
            pytest.fail("Isolated PostgreSQL unavailable")
        yield connect
    finally:
        subprocess.run(["docker", "rm", "-f", name], capture_output=True, check=True, timeout=30)


def test_ac01_published_openapi_matches_factory():
    assert json.loads((SERVICE / "openapi.yaml").read_bytes()) == create_app(lambda **_: {}).openapi()


def test_ac03_ac04_transaction_rolls_back_outage_and_frozen_requests_are_read_only(pg):
    catalog = [{"name": "fixture", "title": "Archivo", "id": "fixture-id"}]
    fetched = []
    ckan_down = False
    selections = []

    def fetch(*_):
        fetched.append(True)
        if ckan_down:
            raise OSError("fixture source unavailable")
        return json.dumps({"success": True, "result": {
            **catalog[0], "private": False, "state": "active", "metadata_modified": "2026-01-01",
            "license_id": "Creative Commons Attribution 4.0", "dataset_publisher_name": "Biblioteca",
        }}).encode()

    class E5:
        def embed(self, inputs, **_):
            return [[1.0] + [0.0] * 383 for _ in inputs]

    class Generator:
        outage = True

        def generate(self, **kw):
            selections.append(kw)
            if self.outage:
                raise GatewayUnavailable("fixture outage")
            return "Biblioteca [1]", {"model": kw["model"], "runtime": "fixture"}

    generator = Generator()
    app = create_app(compose_predict(
        lambda: pg("cdke_app"), E5(), CkanClient(catalog, fetch_bytes=fetch), generator,
        PromptBudget(dict.fromkeys(MODEL_ALIASES, lambda _: 100)), "Use evidence", 0.852,
        connect_evaluator=lambda version: pg("cdke_eval_" + version),
    ))
    client = TestClient(app)
    data = {"question": 'Quien publica "Archivo"?', "corpus_version": "v1", "model": MODEL_ALIASES[0]}

    def totals():
        with pg() as conn:
            return conn.execute(
                "SELECT (SELECT count(*) FROM knowledge_gaps), "
                "(SELECT count(*) FROM corpus_records), (SELECT count(*) FROM request_events)"
            ).fetchone()

    rejected = client.post("/predict", json=data)
    assert rejected.status_code == 503
    assert rejected.json()["error"]["code"] == "backend_unavailable"
    assert "answer" not in rejected.json() and totals() == (0, 0, 0)
    ckan_down = True

    source_failed = client.post("/predict", json=data, headers={"X-Request-ID": "fixture-ckan-source-failure"})
    assert source_failed.status_code == 503
    assert totals() == (1, 0, 1)
    with pg() as conn:
        assert conn.execute("SELECT status FROM knowledge_gaps").fetchone() == ("open",)
        assert conn.execute("SELECT request_id, outcome, error_type FROM request_events").fetchone() == (
            "fixture-ckan-source-failure", "source_failure", "ckan_unavailable",
        )
    repeated_source = client.post("/predict", json=data, headers={"X-Request-ID": "fixture-ckan-source-failure"})
    assert repeated_source.status_code == 400 and repeated_source.json()["error"]["code"] == "invalid_request_id"
    assert totals() == (1, 0, 1)
    ckan_down = False

    generator.outage = False
    ok = client.post("/predict", json=data)
    assert ok.status_code == 200 and ok.json()["citations"][0]["source_id"] == "fixture-id"
    assert totals() == (1, 1, 2) and len(fetched) == 4 and len(selections) == 2

    frozen = client.post("/predict", json={**data, "evaluation_mode": True})
    assert frozen.json()["outcome"] == "abstained"
    assert totals() == (1, 1, 2) and len(fetched) == 4 and len(selections) == 2

def test_expired_commit_is_rejected_by_the_real_database(pg, monkeypatch):
    entered, release, finished = Event(), Event(), Event()
    results = []
    # Before the fix, the adapter calls the driver's unconditional commit at this boundary.
    write = getattr(server, "commit_prediction", lambda conn, *_: conn.commit())

    def delayed(connection, *args):
        entered.set()
        try:
            assert release.wait(5)
            write(connection, *args)
            results.append("committed")
        except psycopg.errors.QueryCanceled:
            results.append("expired")
            raise
        finally:
            finished.set()

    class ConnectionBeforeFix:
        def __init__(self, connection):
            object.__setattr__(self, "connection", connection)

        def __getattr__(self, name):
            return getattr(self.connection, name)

        def __setattr__(self, name, value):
            setattr(self.connection, name, value)

        def commit(self):
            delayed(self.connection)

    guarded_commit = hasattr(server, "commit_prediction")
    if guarded_commit:
        monkeypatch.setattr(server, "commit_prediction", delayed)

    def connect():
        connection = pg("cdke_app")
        return connection if guarded_commit else ConnectionBeforeFix(connection)

    monkeypatch.setattr(server, "run_flow", lambda *_args, enrich, **_kwargs: {
        "outcome": "abstained",
        "gap_id": enrich(question="fixture", corpus_version="v0")["gap_id"],
        "answer": None, "citations": [], "corpus_version": "v0", "model": MODEL_ALIASES[0],
    })
    predict = compose_predict(
        connect, None, SimpleNamespace(catalog={}), SimpleNamespace(generate=None), None, "", 0.5,
    )
    data = {"question": "fixture", "corpus_version": "v0", "model": MODEL_ALIASES[0]}
    with TestClient(create_app(predict, request_timeout_s=0.75)) as client:
        try:
            response = client.post("/predict", json=data, headers={"X-Request-ID": "expired-at-commit"})
            assert entered.is_set() and response.status_code == 503
            assert response.json()["error"] == {
                "code": "persistence_outcome_unknown", "type": "infrastructure",
            }
            assert response.headers["X-Request-ID"] == "expired-at-commit"
        finally:
            release.set()
            assert finished.wait(3)
    assert results == ["expired"]
    with pg() as conn:
        assert conn.execute("SELECT count(*) FROM knowledge_gaps").fetchone() == (0,)
        assert conn.execute("SELECT count(*) FROM request_events").fetchone() == (0,)

def prediction_with_provisional_gap(pg, monkeypatch, *, timeout=2):
    def recover(*_args, enrich, request_id, corpus_version, **_kwargs):
        gap = enrich(question="fixture", corpus_version=corpus_version)
        return {
            "request_id": request_id, "outcome": "abstained", "gap_id": gap["gap_id"], "answer": None,
            "citations": [], "corpus_version": corpus_version, "model": MODEL_ALIASES[0],
        }

    monkeypatch.setattr(server, "run_flow", recover)
    predict = compose_predict(
        lambda: pg("cdke_app"), None, SimpleNamespace(catalog={}),
        SimpleNamespace(generate=None), None, "", 0.5,
    )
    return TestClient(create_app(predict, request_timeout_s=timeout))


@pytest.mark.parametrize("confirmation_lost", [False, True])
def test_ac04_distinguishes_confirmed_rejection_and_lost_acknowledgement(pg, monkeypatch, confirmation_lost):
    write = server.commit_prediction

    def finish(connection, cutoff):
        if confirmation_lost:
            write(connection, cutoff)
            raise psycopg.OperationalError("fixture lost acknowledgement")
        write(connection, cutoff - timedelta(seconds=120))

    monkeypatch.setattr(server, "commit_prediction", finish)
    request_id = "fixture-commit-outcome"
    with prediction_with_provisional_gap(pg, monkeypatch) as client:
        response = client.post("/predict", headers={"X-Request-ID": request_id}, json={
            "question": "fixture", "corpus_version": "v0", "model": MODEL_ALIASES[0],
        })
    expected = "persistence_outcome_unknown" if confirmation_lost else "backend_unavailable"
    assert response.status_code == 503 and response.headers["X-Request-ID"] == request_id
    assert response.json() == {"request_id": request_id, "error": {"code": expected, "type": "infrastructure"}}
    with pg() as conn:
        assert conn.execute("SELECT count(*) FROM knowledge_gaps").fetchone() == (int(confirmation_lost),)
        events = conn.execute("SELECT request_id FROM request_events").fetchall()
        assert events == ([(request_id,)] if confirmation_lost else [])


def test_ac04_does_not_submit_commit_without_the_reserved_time(pg, monkeypatch):
    calls = []
    write = server.commit_prediction

    def observe(connection, cutoff):
        calls.append(True)
        return write(connection, cutoff)

    monkeypatch.setattr(server, "commit_prediction", observe)
    request_id = "fixture-insufficient-reserve"
    with prediction_with_provisional_gap(pg, monkeypatch, timeout=0.125) as client:
        response = client.post("/predict", headers={"X-Request-ID": request_id}, json={
            "question": "fixture", "corpus_version": "v0", "model": MODEL_ALIASES[0],
        })
    assert response.status_code == 503 and response.headers["X-Request-ID"] == request_id
    assert response.json()["error"]["code"] == "backend_unavailable"
    assert calls == []
    with pg() as conn:
        assert conn.execute("SELECT count(*) FROM knowledge_gaps").fetchone() == (0,)
        assert conn.execute("SELECT count(*) FROM request_events").fetchone() == (0,)


def test_ac04_deadline_while_commit_acknowledgement_is_pending(pg, monkeypatch):
    committed, release, finished = Event(), Event(), Event()
    write = server.commit_prediction

    def delay_acknowledgement(connection, cutoff):
        write(connection, cutoff)
        committed.set()
        try:
            assert release.wait(5)
        finally:
            finished.set()

    monkeypatch.setattr(server, "commit_prediction", delay_acknowledgement)
    request_id = "fixture-delayed-commit-ack"
    with prediction_with_provisional_gap(pg, monkeypatch, timeout=0.75) as client:
        try:
            response = client.post("/predict", headers={"X-Request-ID": request_id}, json={
                "question": "fixture", "corpus_version": "v0", "model": MODEL_ALIASES[0],
            })
            assert committed.is_set() and not finished.is_set() and response.status_code == 503
            assert response.headers["X-Request-ID"] == request_id
            assert response.json() == {
                "request_id": request_id,
                "error": {"code": "persistence_outcome_unknown", "type": "infrastructure"},
            }
            with pg() as conn:
                assert conn.execute("SELECT count(*) FROM knowledge_gaps").fetchone() == (1,)
                assert conn.execute("SELECT request_id FROM request_events").fetchall() == [(request_id,)]
        finally:
            release.set()
            assert finished.wait(3)



def test_ac04_deadline_returns_already_confirmed_result_while_logging_is_pending(pg, monkeypatch):
    logging_started, release, finished = Event(), Event(), Event()

    def delayed_log(*_):
        logging_started.set()
        try:
            assert release.wait(5)
        finally:
            finished.set()

    monkeypatch.setattr(server, "LOGGER", SimpleNamespace(info=delayed_log))
    request_id = "fixture-acknowledged-commit"
    with prediction_with_provisional_gap(pg, monkeypatch, timeout=0.75) as client:
        try:
            response = client.post("/predict", headers={"X-Request-ID": request_id}, json={
                "question": "fixture", "corpus_version": "v0", "model": MODEL_ALIASES[0],
            })
            assert logging_started.is_set() and not finished.is_set() and response.status_code == 200
            assert response.headers["X-Request-ID"] == request_id
            assert response.json()["outcome"] == "abstained"
            with pg() as conn:
                assert conn.execute("SELECT request_id FROM request_events").fetchall() == [(request_id,)]
        finally:
            release.set()
            assert finished.wait(3)


def test_ac04_reused_request_id_cannot_commit_an_uncorrelatable_gap(pg, monkeypatch):
    request_id = "fixture-reused-request-id"
    with prediction_with_provisional_gap(pg, monkeypatch) as client:
        for version, status in (("v0", 200), ("v1", 400)):
            response = client.post("/predict", headers={"X-Request-ID": request_id}, json={
                "question": "fixture", "corpus_version": version, "model": MODEL_ALIASES[0],
            })
            assert response.status_code == status and response.headers["X-Request-ID"] == request_id
        assert response.json()["error"]["code"] == "invalid_request_id"
    with pg() as conn:
        assert conn.execute("SELECT corpus_version FROM knowledge_gaps").fetchall() == [("v0",)]
        assert conn.execute("SELECT request_id, corpus_version FROM request_events").fetchall() == [(request_id, "v0")]
