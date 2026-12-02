"""Observable, sanitized events for the UNLu CDKE request lifecycle."""
import json
import logging

from test_dei_6 import ALIAS, BODY, row

from fastapi.testclient import TestClient

from cdke.api.main import create_app
from cdke.gateway.client import GatewayUnavailable
from cdke.orchestration.flow import run_flow
from cdke.retrieval.budget import MODEL_ALIASES, PromptBudget


def test_prediction_telemetry_correlates_without_exporting_request_content(caplog):
    def generate(**_):
        return "Biblioteca [1]", {"model": ALIAS}

    class Retriever:
        def search(self, *_args, **_kwargs):
            return [row()]

    def predict(**kwargs):
        kwargs.pop("evaluation_mode")
        return run_flow(
            **kwargs, retriever=Retriever(), threshold=0.852, enrich=None,
            index_delta=None, generate=generate,
            budget=PromptBudget(dict.fromkeys(MODEL_ALIASES, lambda _: 100)),
            instructions="private prompting fixture",
        )

    with caplog.at_level(logging.INFO, logger="cdke.telemetry"):
        client = TestClient(create_app(predict, open_gap_count=lambda: 2))
        result = client.post(
            "/predict", json=BODY,
            headers={"X-Request-ID": "dei12-correlated", "Authorization": "sensitive-header-fixture"},
        )
    assert result.status_code == 200
    events = [json.loads(record.message) for record in caplog.records if record.name == "cdke.telemetry"]
    assert [event["event"] for event in events] == [
        "cdke_request", "cdke_retrieval", "cdke_gateway", "cdke_response",
    ]
    assert all(event["request_id"] == "dei12-correlated" for event in events)
    assert events[-1]["outcome"] == "answered"
    assert events[-1]["duration_seconds"] >= 0
    assert not any(value in caplog.text for value in (
        "private prompting fixture", "sensitive-header-fixture", BODY["question"],
    ))

    metrics = client.get("/metrics").text
    assert "cdke_api_request_duration_seconds_count{outcome=\"answered\"} 1" in metrics
    assert "cdke_api_inflight 0" in metrics and "cdke_open_gaps 2" in metrics
    assert "dei12-correlated" not in metrics


def test_infrastructure_failures_are_visible_as_bounded_metrics():
    def unavailable(**_):
        raise GatewayUnavailable("sensitive diagnostic fixture")

    client = TestClient(create_app(unavailable, ready=lambda: False))
    result = client.post("/predict", json=BODY, headers={"X-Request-ID": "dei12-outage"})
    assert result.status_code == 503
    metrics = client.get("/metrics").text
    assert "cdke_api_request_duration_seconds_count{outcome=\"infrastructure\"} 1" in metrics
    assert "cdke_api_unavailable_total 1" in metrics
    assert "cdke_api_backend_ready 0" in metrics
    assert "sensitive diagnostic fixture" not in metrics
