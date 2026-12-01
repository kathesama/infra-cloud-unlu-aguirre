import hashlib
import json
from pathlib import Path
import sys

from fastapi.testclient import TestClient
import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from cdke.api.main import create_app  # noqa: E402

ALIAS = "qwen3-14b-awq"
QUESTION = 'Quien publica "Archivo"?'
BODY = {"question": QUESTION, "model": ALIAS, "corpus_version": "v1"}


def abstain(**kw):
    return dict(request_id=kw["request_id"], outcome="abstained", answer=None, citations=[],
                gap_id=None, corpus_version=kw["corpus_version"], model=kw["model"], degraded=False)


def test_ac01_preserves_correlation_header():
    response = TestClient(create_app(abstain)).post("/predict", json=BODY, headers={"X-Request-ID": "trace-1"})
    assert response.status_code == 200
    assert response.headers.get("X-Request-ID") == response.json()["request_id"] == "trace-1"


def test_ac01_validation_does_not_echo_body():
    response = TestClient(create_app(abstain)).post("/predict", json={**BODY, "model": "private-fixture"})
    assert response.status_code == 422
    assert "private-fixture" not in response.text
    assert response.json()["error"]["code"] == "invalid_request"


def row(version="v1"):
    content = "Dataset: Archivo. Publisher: Biblioteca"
    return dict(id="row", source_id="source", source_url="https://datos.gob.ar/example",
                source_hash="a" * 64, content_hash=hashlib.sha256(content.encode()).hexdigest(),
                corpus_version=version, content=content, metadata={"title": "Archivo", "kind": "dataset_publisher_name"},
                vector_score=0.9)


def test_ac02_citation_must_refer_to_selected_row():
    from cdke.orchestration.flow import run_flow
    from cdke.retrieval.budget import MODEL_ALIASES, PromptBudget
    from cdke.retrieval.citations import CitationError

    class Retriever:
        def search(self, *_args, **_kwargs):
            return [row()]

    def generator(**kw):
        assert "[1]" in kw["messages"][1]["content"]
        return "Biblioteca [2]", {"model": ALIAS}

    with pytest.raises(CitationError):
        run_flow(QUESTION, corpus_version="v1", model=ALIAS, request_id="r1", retriever=Retriever(),
                 threshold=0.852, enrich=None, index_delta=None, generate=generator,
                 budget=PromptBudget(dict.fromkeys(MODEL_ALIASES, lambda _: 100)), instructions="Use evidence")


@pytest.mark.parametrize("frozen", [True, False])
def test_ac03_retrieves_exactly_twice_or_skips_enrichment_when_frozen(frozen):
    from cdke.orchestration.flow import run_flow
    from cdke.retrieval.budget import MODEL_ALIASES, PromptBudget

    delta = "v1-gap-" + "f" * 12
    calls = []

    class Retriever:
        def search(self, _question, **kw):
            calls.append("retrieve")
            return [row(delta)] if kw.get("delta_version") else []

    def enrich(**_):
        calls.append("enrich")
        return {"outcome": "resolved", "corpus_version": delta, "gap_id": "gap"}

    def index(version):
        assert version == delta
        calls.append("index")

    def generate(**_):
        calls.append("generate")
        return "Biblioteca [1]", {"model": ALIAS, "runtime": "fixture"}

    result = run_flow(QUESTION, corpus_version="v1", model=ALIAS, request_id="trace-1",
                      retriever=Retriever(), threshold=0.852, enrich=enrich, index_delta=index, generate=generate,
                      budget=PromptBudget(dict.fromkeys(MODEL_ALIASES, lambda _: 100)), instructions="Use evidence",
                      allow_enrichment=not frozen)
    if frozen:
        assert calls == ["retrieve"] and result["outcome"] == "abstained"
    else:
        assert calls == ["retrieve", "enrich", "index", "retrieve", "generate"]
        assert result["outcome"] == "answered" and result["generation"]["runtime"] == "fixture"


def test_ac04_edge_outage_breaker_and_recovery():
    from cdke.gateway.client import GatewayClient, GatewayUnavailable

    time = [100]
    outage = [True]
    attempts = []
    artifact = {
        "model_id": "fixture", "model_revision": "pin", "artifact_sha256": "a" * 64, "runtime": "vllm-fixture",
    }

    def upstream(request):
        attempts.append(request.url.path)
        assert request.headers["authorization"] == "Bearer fixture"
        assert request.headers["cf-access-client-id"] == "fixture-id"
        if outage[0]:
            return httpx.Response(524)
        if request.url.path == "/v1/models":
            return httpx.Response(200, json={"data": [{"id": ALIAS, "cdke": artifact}]})
        assert request.headers["x-request-id"] == "case"
        assert json.loads(request.content)["stream"] is False
        return httpx.Response(200, headers={"X-Request-ID": "case"}, json={
            "model": ALIAS, "cdke": {**artifact, "request_id": "case"},
            "choices": [{"finish_reason": "stop", "message": {"content": "Biblioteca [1]"}}],
            "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
        })

    gateway = GatewayClient("https://fixture.example", "fixture", {ALIAS: artifact},
                            access=("fixture-id", "fixture-secret"), failure_threshold=1,
                            cooldown_s=5, clock=lambda: time[0], transport=httpx.MockTransport(upstream))
    with pytest.raises(GatewayUnavailable):
        gateway.generate(model=ALIAS, messages=[], request_id="case")
    with pytest.raises(GatewayUnavailable):
        gateway.generate(model=ALIAS, messages=[], request_id="case")
    assert len(attempts) == 1
    outage[0] = False
    time[0] += 6
    answer, proof = gateway.generate(model=ALIAS, messages=[], request_id="case")
    assert answer == "Biblioteca [1]"
    assert proof["request_id"] == "case"
    assert proof["usage"]["total_tokens"] == 15
