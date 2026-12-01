"""Exercise the installed API contract in the candidate image without external dependencies."""
import json
from pathlib import Path

from fastapi.testclient import TestClient
from jinja2 import Environment

from cdke.api.main import create_app


def fixture(**params):
    return {
        "request_id": params["request_id"], "outcome": "abstained", "answer": None, "citations": [],
        "gap_id": None, "corpus_version": params["corpus_version"], "model": params["model"],
    }


assert Environment().from_string("{{ message }}").render(message="fixture") == "fixture"
app = create_app(fixture)
assert app.openapi() == json.loads(Path("/app/openapi.yaml").read_bytes())
with TestClient(app) as client:
    assert client.get("/healthz?ready=true").json() == {"status": "ready"}
    response = client.post("/predict", headers={"X-Request-ID": "ci-fixture"}, json={
        "question": "Fixture", "model": "qwen3-14b-awq", "corpus_version": "v0", "evaluation_mode": True,
    })
    assert response.status_code == 200 and response.json()["outcome"] == "abstained"
    assert response.headers["X-Request-ID"] == "ci-fixture"
    assert "cdke_api_inflight 0" in client.get("/metrics").text
print("CDKE Python image contract and smoke passed.")
