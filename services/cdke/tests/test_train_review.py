"""Regression tests for the consolidated train review findings."""
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from threading import Event

import httpx
import pytest
from fastapi.testclient import TestClient

SERVICE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(SERVICE / "src"), str(SERVICE / "evaluation")]

from cdke.api import server  # noqa: E402
from cdke.api.main import create_app  # noqa: E402
from cdke.embeddings.client import EmbeddingsClient  # noqa: E402
from cdke.embeddings.profile import MODEL_NAME, REVISION  # noqa: E402
from cdke.retrieval.hybrid import PostgresHybridRetriever  # noqa: E402


@pytest.mark.parametrize("payload", [[], {
    "model": MODEL_NAME, "cdke": {"revision": REVISION, "device": "cpu"},
    "object": "list", "data": [None],
}])
def test_malformed_e5_payload_is_a_typed_dependency_error(payload):
    client = EmbeddingsClient("http://e5.test", httpx.MockTransport(
        lambda _: httpx.Response(200, json=payload),
    ))
    with pytest.raises(ValueError, match="E5|Embedding"):
        client.embed(["fixture"], input_type="query")

    def predict(*, question, corpus_version, **_):
        # Invalid E5 data must fail before the retriever needs PostgreSQL.
        return PostgresHybridRetriever(None, client).search(question, corpus_version=corpus_version)

    with TestClient(create_app(predict)) as api:
        response = api.post("/predict", headers={"X-Request-ID": "invalid-e5"}, json={
            "question": "fixture", "corpus_version": "v0", "model": "qwen3-14b-awq",
        })
    assert response.status_code == 503
    assert response.headers["X-Request-ID"] == "invalid-e5"
    assert response.json() == {
        "request_id": "invalid-e5",
        "error": {"code": "backend_unavailable", "type": "infrastructure"},
    }


def test_request_deadline_keeps_slot_until_worker_exits():
    started, release, exited = Event(), Event(), Event()

    def predict(**_):
        started.set()
        try:
            release.wait(3)
        finally:
            exited.set()
        return {"outcome": "abstained"}

    body = {"question": "fixture", "model": "qwen3-14b-awq", "corpus_version": "v0"}
    with TestClient(create_app(predict, max_inflight=1, request_timeout_s=0.15)) as client:
        try:
            response = client.post("/predict", json=body)
            assert response.status_code == 503 and started.is_set()
            assert response.json()["error"]["type"] == "infrastructure"
            assert client.post("/predict", json=body).status_code == 429
        finally:
            release.set()
            assert exited.wait(2)


def test_gateway_rejects_other_origin_before_reading_credentials(monkeypatch):
    monkeypatch.setenv("CDKE_ROOT", str(SERVICE))
    monkeypatch.setenv("GATEWAY_URL", "https://elsewhere.example")
    monkeypatch.setattr(server, "credential", lambda *_: pytest.fail("Read credential for an unapproved origin"))
    with pytest.raises(ValueError, match="authorized"):
        server.build_app()


def test_public_runner_rejects_substituted_seal(tmp_path):
    import sealed_inputs

    (tmp_path / "seal.json").write_text(json.dumps({"files": {}}))
    with pytest.raises(ValueError, match="seal"):
        sealed_inputs.read_frozen_input(tmp_path)



def test_all_invalid_cells_archive_without_judge_files(tmp_path):
    import finish
    from sealed_inputs import verified_policy

    freeze = verified_policy()
    finish.write(tmp_path / "final.mask.private.json", {})
    runs = {alias: {
        "observedUtc": "2026-12-01T00:00:00Z", "driver": "fixture",
        "images": {"cdke-api": "fixture", "cdke-e5": "fixture"}, "gpu": {"device": "fixture"},
    } for alias in freeze["model_order"]}
    cells = {(alias, version): {
        "rows": [], "effective_gateway": {"digest": "fixture"},
        "index_identity": {"count": 1}, "disposition": "infrastructure",
    } for alias in runs for version in freeze["corpus_order"]}
    finish.build_archive(tmp_path, freeze, {}, runs, cells)
    report = finish.read(tmp_path / "results.safe.json")
    assert len(report["results"]) == 4
    assert report["quadratic_weighted_kappa"] is None
    assert report["paired_judgments"] == 0
    assert report["primary_ranking_permitted"] is False

def test_measurement_import_and_executable_reject_unsealed_rows(tmp_path, monkeypatch):
    import cell_runner

    rows = [{"id": str(index), "question": "synthetic"} for index in range(25)]
    monkeypatch.setenv("CDKE_ROOT", str(tmp_path))
    with pytest.raises(ValueError, match="projection"):
        cell_runner.evaluate(rows, model="qwen3-14b-awq", corpus="v0")
    result = subprocess.run(
        [sys.executable, "-B", str(SERVICE / "evaluation/cell_runner.py")],
        input=json.dumps({"model": "qwen3-14b-awq", "rows": rows}),
        text=True, capture_output=True, timeout=10, check=False,
        env={**os.environ, "PYTHONPATH": str(SERVICE / "src")},
    )
    assert result.returncode != 0 and not result.stdout
    assert "verified run_cell.py launcher" in result.stderr


def test_evaluation_records_gateway_discovery_outage(tmp_path, monkeypatch):
    import cell_runner
    from contextlib import nullcontext
    from types import SimpleNamespace

    monkeypatch.setenv("CDKE_ROOT", str(SERVICE))
    monkeypatch.setenv("CDKE_TOKENIZER_ROOT", str(tmp_path))
    for key in ("POSTGRES_PASSWORD_FILE", "POSTGRES_EVAL_V0_PASSWORD_FILE"):
        (tmp_path / key).write_text("fixture")
        monkeypatch.setenv(key, str(tmp_path / key))
    monkeypatch.setattr(cell_runner.server, "load_token_counters", lambda *_: {})
    monkeypatch.setattr(cell_runner.server, "PromptBudget", lambda *_: None)
    monkeypatch.setattr(cell_runner.psycopg, "connect", lambda **_: nullcontext(SimpleNamespace(commit=lambda: None)))
    monkeypatch.setattr(cell_runner, "identity", lambda *_: {"count": 667, "probe_sha256": "fixture"})
    monkeypatch.setattr(cell_runner, "counts", lambda _: [0, 0])
    monkeypatch.setattr("sealed_inputs.verify_projection", lambda _: None)
    monkeypatch.setattr(cell_runner, "verify_projection", lambda _: None, raising=False)

    def discovery(*_):
        raise httpx.ConnectError("fixture discovery transport failed")

    monkeypatch.setattr(cell_runner, "gateway_info", discovery)
    cell = cell_runner.evaluate([{}] * 25, model="qwen3-14b-awq", corpus="v0")
    assert cell["disposition"] == "infrastructure" and cell["rows"] == []
    assert cell["state_unchanged"] and not cell["effective_gateway"]


def test_archive_partial_matrix_aligns_ranks_by_case_identity(tmp_path):
    import finish
    from sealed_inputs import verified_policy

    freeze = verified_policy()
    truth = {f"sealed-{i}": {"answerable": i < 20} for i in range(25)}
    rows = [{"case": key, "rank": 1 if row["answerable"] else None, "http": 502}
            for key, row in truth.items()]
    rows[0], rows[-1] = rows[-1], rows[0]
    finish.write(tmp_path / "final.mask.private.json", {})
    runs = {alias: {
        "observedUtc": "2026-12-01T00:00:00Z", "driver": "fixture",
        "images": {"cdke-api": "fixture", "cdke-e5": "fixture"}, "gpu": {"device": "fixture"},
    } for alias in freeze["model_order"]}
    cells = {(alias, version): {
        "rows": [], "effective_gateway": {}, "index_identity": None,
        "disposition": "infrastructure",
    } for alias in runs for version in freeze["corpus_order"]}
    key = (freeze["model_order"][0], "v0")
    cells[key] = {
        "rows": rows, "effective_gateway": {"digest": "fixture"},
        "index_identity": {"count": 1}, "disposition": "valid",
    }
    finish.build_archive(tmp_path, freeze, truth, runs, cells)
    report = finish.read(tmp_path / "results.safe.json")
    assert report["results"][0]["retrieval"]["mrr"] == 1
    assert report["primary_ranking_permitted"] is False


def test_predict_explicitly_owns_commit_after_dependent_work(monkeypatch):
    from types import SimpleNamespace

    class Connection:
        committed = False
        closed = False

        def __enter__(self):
            return self

        def __exit__(self, *_):
            pytest.fail("Prediction delegated commit to the implicit context manager")

        def execute(self, sql, *_):
            if sql == "SELECT clock_timestamp()":
                return self
            return SimpleNamespace(rowcount=1)

        def fetchone(self):
            return (datetime.now(timezone.utc),)

        def commit(self):
            self.committed = True

        def close(self):
            self.closed = True

    connection = Connection()
    monkeypatch.setattr(server, "commit_prediction", lambda conn, _deadline: conn.commit())
    monkeypatch.setattr(server, "run_flow", lambda *_, **__: {"outcome": "abstained"})
    predict = server.compose_predict(
        lambda: connection, None, SimpleNamespace(catalog={}), SimpleNamespace(generate=None), None, "", 0.5,
    )
    predict(question="fixture", corpus_version="v0", model="model", request_id="fixture", evaluation_mode=False)
    assert connection.committed and connection.closed


def test_expired_prediction_closes_without_sending_commit(monkeypatch):
    from types import SimpleNamespace

    inserting, release, closed = Event(), Event(), Event()

    class Connection:
        committed = False

        def execute(self, sql, *_):
            if sql == "SELECT clock_timestamp()":
                return self
            inserting.set()
            release.wait(3)
            return SimpleNamespace(rowcount=1)

        def fetchone(self):
            return (datetime.now(timezone.utc),)

        def commit(self):
            self.committed = True

        def close(self):
            closed.set()

    connection = Connection()
    monkeypatch.setattr(server, "commit_prediction", lambda conn, _deadline: conn.commit())
    monkeypatch.setattr(server, "run_flow", lambda *_, **__: {"outcome": "abstained"})
    predict = server.compose_predict(
        lambda: connection, None, SimpleNamespace(catalog={}), SimpleNamespace(generate=None), None, "", 0.5,
    )
    body = {"question": "fixture", "corpus_version": "v0", "model": "qwen3-14b-awq"}
    with TestClient(create_app(predict, request_timeout_s=0.2)) as api:
        try:
            response = api.post("/predict", json=body)
            assert response.status_code == 503 and inserting.is_set()
        finally:
            release.set()
            assert closed.wait(2)
    assert not connection.committed
