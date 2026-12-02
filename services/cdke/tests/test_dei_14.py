import runpy
from pathlib import Path

import pytest

MATRIX = Path(__file__).resolve().parents[3] / "loadtest/cdke/matrix.py"


def harness():
    assert MATRIX.is_file(), "The versioned fixed-capacity matrix is missing"
    return runpy.run_path(str(MATRIX))


def cell(replicas=1, concurrency=1):
    return {
        "plannedReplicas": replicas, "beforeReady": replicas, "afterReady": replicas,
        "concurrency": concurrency, "batches": 3, "durationSeconds": 2.0,
        "successes": 1, "api429": 1, "gateway429": 0, "unknown429": 0,
        "queueTimeouts": 0, "clientTimeouts": 1, "unavailable": 0, "otherErrors": 0,
        "successLatencyMs": {"p50": 110, "p95": 110, "max": 110},
    }


def test_ac01_requires_the_exact_cartesian_product():
    matrix = harness()
    assert list(matrix["CELLS"]) == [
        (replicas, concurrency) for replicas in (1, 2, 3) for concurrency in (1, 2, 5, 10)
    ]
    rows = []
    for replicas, concurrency in matrix["CELLS"]:
        trial = cell(replicas, concurrency)
        trial["successes"] += 3 * (concurrency - 1)
        rows.append(trial)
    assert len(matrix["summarize"](rows)) == 12
    with pytest.raises(ValueError, match="missing or duplicate"):
        matrix["summarize"](rows[:-1] + [rows[0]])


def test_ac01_rejects_drift_and_excludes_rejections_and_timeouts_from_success():
    matrix = harness()
    result = matrix["summarize_cell"](cell())
    assert result["successfulRequestsPerSecond"] == 0.5
    assert result["total429"] == 1 and result["totalTimeouts"] == 1
    with pytest.raises(ValueError, match="replica"):
        matrix["summarize_cell"](dict(cell(), afterReady=2))
