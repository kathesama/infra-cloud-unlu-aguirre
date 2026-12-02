"""Validate the 12 fixed DEI-14 cells and report successful service only."""
from __future__ import annotations

import json
import math
import sys

CELLS = tuple((replicas, requests) for replicas in (1, 2, 3) for requests in (1, 2, 5, 10))
BATCHES = 3
COUNTERS = ("successes", "api429", "gateway429", "unknown429",
            "queueTimeouts", "clientTimeouts", "unavailable", "otherErrors")


def summarize_cell(row):
    replicas, concurrency = row["plannedReplicas"], row["concurrency"]
    if (replicas, concurrency) not in CELLS or row["beforeReady"] != replicas or row["afterReady"] != replicas:
        raise ValueError("Observed replica count differs from the planned cell")
    counters = [row[key] for key in COUNTERS]
    if row["batches"] != BATCHES or any(type(value) is not int or value < 0 for value in counters):
        raise ValueError("Invalid batch or classification counts")
    if sum(counters) != BATCHES * concurrency:
        raise ValueError("Not all requests contribute exactly one classified outcome")
    duration = row["durationSeconds"]
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("Invalid load cell duration")
    latency = row["successLatencyMs"]
    if row["successes"]:
        values = [latency[field] for field in ("p50", "p95", "max")]
        if values != sorted(values) or any(not math.isfinite(value) or value < 0 for value in values):
            raise ValueError("Invalid successful response latency")
    elif latency is not None:
        raise ValueError("A cell without successes cannot report successful latency")
    return {
        **row,
        "successfulRequestsPerSecond": round(row["successes"] / duration, 3),
        "total429": row["api429"] + row["gateway429"] + row["unknown429"],
        "totalTimeouts": row["queueTimeouts"] + row["clientTimeouts"],
    }


def summarize(rows):
    keys = [(row["plannedReplicas"], row["concurrency"]) for row in rows]
    if len(keys) != len(CELLS) or set(keys) != set(CELLS):
        raise ValueError("Fixed load matrix has a missing or duplicate cell")
    return sorted((summarize_cell(row) for row in rows),
                  key=lambda row: (row["plannedReplicas"], row["concurrency"]))


if __name__ == "__main__":
    print(json.dumps(summarize(json.load(sys.stdin)), indent=2, sort_keys=True))
