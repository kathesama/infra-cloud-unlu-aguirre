import hashlib
import json
import runpy
from pathlib import Path

import pytest

EVALUATOR = Path(__file__).resolve().parents[1] / "evaluation" / "protocol.py"


def evaluator():
    assert EVALUATOR.is_file(), "The independent frozen evaluation contract is absent"
    return runpy.run_path(str(EVALUATOR))


def dataset(count, positive, offset):
    return [
        {"id": f"fixture-{i+offset}", "question": f"Private synthetic item {i+offset}",
         "answerable": i < positive, "source_id": str(i+offset) if i < positive else None}
        for i in range(count)
    ]


def test_ac01_rejects_a_changed_seal_or_split_overlap():
    evaluate = evaluator()
    dev = json.dumps(dataset(24, 16, 1)).encode()
    final = json.dumps(dataset(25, 20, 25)).encode()
    seal = {"development.json": hashlib.sha256(dev).hexdigest(),
            "final.json": hashlib.sha256(final).hexdigest()}
    assert len(evaluate["read_splits"](dev, final, seal)[1]) == 25
    with pytest.raises(ValueError, match="Seal mismatch"):
        evaluate["read_splits"](dev, final + b" ", seal)
    duplicate = json.dumps(dataset(25, 20, 24)).encode()
    with pytest.raises(ValueError, match="overlap"):
        evaluate["read_splits"](dev, duplicate, dict(seal, **{"final.json": hashlib.sha256(duplicate).hexdigest()}))


def test_ac02_retrieval_denominator_and_agreement_are_independent():
    evaluate = evaluator()
    final = dataset(25, 20, 25)
    ranks = [1, 2, None] + [None] * 17 + [None] * 5
    values = evaluate["retrieval_metrics"](final, ranks)
    assert values["answerable"] == 20
    assert values["hit_at_1"] == 0.05 and values["hit_at_5"] == 0.1
    assert values["mrr"] == 0.075
    assert evaluate["weighted_kappa"]([0, 2, 4], [0, 2, 4]) == 1
    assert evaluate["weighted_kappa"]([4, 4], [4, 4]) is None
    assert evaluate["ordinal"]([3, 4, 2, 4]) == 3


def test_ac02_rejects_missing_judge_scores_and_incomplete_metadata():
    evaluate = evaluator()
    score = {"id":"x", "scores":[4, 4, 4, 4], "rationale":["ok"] * 4}
    assert evaluate["judge_scores"](["x"], [score])["x"]["overall"] == 4
    with pytest.raises(ValueError, match="missing or duplicate"):
        evaluate["judge_scores"](["x", "y"], [score])
    with pytest.raises(ValueError, match="metadata"):
        evaluate["check_metadata"]({"run_id":"one"})


def test_ac05_rejects_raw_data_and_run_key_mismatch():
    import base64

    archive = runpy.run_path(str(EVALUATOR.with_name("archive_gcs.py")))
    version, run = "freeze-" + "a" * 12, "dei9-20261201T120000Z"
    prefix = f"runs/{version}/{run}"
    keys = [f"configurations/{version}/configuration.json", f"{prefix}/results.json"]
    keys.extend(f"{prefix}/{model}/{corpus}/metadata.json"
                for model in archive["MODELS"] for corpus in ("v0", "v1"))

    def item(key, content):
        data = json.dumps(content).encode()
        return {"key": key, "data": base64.b64encode(data).decode(),
                "sha256": hashlib.sha256(data).hexdigest()}

    artifacts = [item(key, {"tally": 1}) for key in keys]
    bundle = {"bucket": "synthetic-bucket", "version": version, "run_id": run,
              "artifacts": artifacts}
    assert len(list(archive["objects"](bundle))) == 6
    artifacts[-1] = item(keys[-1], {"nested": {"expected_answer": "fixture"}})
    with pytest.raises(ValueError, match="restricted field"):
        list(archive["objects"](bundle))
    artifacts[-1] = item(keys[-1].replace(run, "dei9-20261201T130000Z"), {"tally": 1})
    with pytest.raises(ValueError, match="Expected one configuration"):
        list(archive["objects"](bundle))
