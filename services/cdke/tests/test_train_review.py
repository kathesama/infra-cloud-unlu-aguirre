"""Regression tests for the consolidated train review findings."""
import json
import sys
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
