"""Bounded request measurements and structured logging for CDKE."""
from __future__ import annotations

import json
import logging
from time import monotonic

LOGGER = logging.getLogger(__name__)
OUTCOMES = ("answered", "abstained", "validation", "capacity", "model_output", "infrastructure", "internal")
STATUS_OUTCOMES = {
    400: "validation",
    422: "validation",
    429: "capacity",
    502: "model_output",
    503: "infrastructure",
    504: "infrastructure",
}


def event(name, request_id, **measurements):
    LOGGER.info("%s", json.dumps({"event": name, "request_id": request_id, **measurements},
                                 separators=(",", ":"), sort_keys=True))


def elapsed_since(started):
    return round(monotonic() - started, 6)


class RequestDurations:
    """Fixed outcome series, protected by the owning API's metrics lock."""

    def __init__(self):
        self.samples = {outcome: (0, 0.0) for outcome in OUTCOMES}

    def observe(self, outcome, seconds):
        count, total = self.samples[outcome]
        self.samples[outcome] = count + 1, total + seconds

    def metrics(self):
        name = "cdke_api_request_duration_seconds"
        yield f"# TYPE {name} summary"
        for outcome, (count, total) in self.samples.items():
            label = '{outcome="' + outcome + '"}'
            yield f"{name}_count{label} {count}"
            yield f"{name}_sum{label} {total:.6f}"
