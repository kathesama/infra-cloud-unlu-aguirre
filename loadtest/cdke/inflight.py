"""Generate a bounded development load for the DEI-67 metric-response check."""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from uuid import uuid4

API = "http://cdke-api.cdke.svc.cluster.local:8081/predict"
PROMETHEUS = "http://cdke-prometheus.observability.svc.cluster.local:9090"
QUERY = 'sum(cdke_api_inflight{job="cdke_api"} and on(instance) (up{job="cdke_api"} == 1))'
WORKERS = 4
LOAD_SECONDS = 95


def sample():
    with urlopen(PROMETHEUS + "/api/v1/query?" + urlencode({"query": QUERY}), timeout=5) as response:
        points = json.load(response)["data"]["result"]
    if len(points) != 1:
        raise ValueError("Expected exactly one aggregated in-flight series")
    return {"utc": int(points[0]["value"][0]), "value": float(points[0]["value"][1])}


def run(fixture):
    if not fixture.get("answerable") or not fixture.get("source_id") or not fixture.get("question"):
        raise ValueError("An approved answerable development fixture is required")
    payload = json.dumps({
        "question": fixture["question"], "model": "qwen3-14b-awq",
        "corpus_version": "v1", "evaluation_mode": True,
    }).encode()
    initial = sample()
    deadline = time.monotonic() + LOAD_SECONDS

    def worker():
        outcomes = Counter()
        while time.monotonic() < deadline:
            rid = f"dei67-inflight-{uuid4().hex[:12]}"
            request = Request(API, data=payload, method="POST", headers={
                "Content-Type": "application/json", "X-Request-ID": rid,
            })
            try:
                with urlopen(request, timeout=62) as response:
                    result = json.load(response)
                    correct = result.get("outcome") == "answered" and result.get("request_id") == rid
                    correct = correct and any(c["source_id"] == fixture["source_id"] for c in result["citations"])
                    outcomes["answered" if correct else "unexpected_200"] += 1
            except HTTPError as exc:
                outcomes[f"http_{exc.code}"] += 1
                exc.close()
                time.sleep(0.3)
            except (URLError, TimeoutError):
                outcomes["transport_error"] += 1
                time.sleep(0.3)
        return outcomes

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        jobs = [pool.submit(worker) for _ in range(WORKERS)]
        metrics = [initial]
        while time.monotonic() < deadline:
            metrics.append(sample())
            time.sleep(4)
        outcomes = sum((job.result() for job in jobs), Counter())

    return {"workers": WORKERS, "loadSeconds": LOAD_SECONDS, "metrics": metrics, "outcomes": dict(outcomes)}


if __name__ == "__main__":
    print(json.dumps(run(json.load(sys.stdin))))
