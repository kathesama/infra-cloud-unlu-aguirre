"""The GKE-side entry point for the registered final projection."""

import json
import os
import sys

import cell_runner
from sealed_inputs import verified_policy, verify_projection


def main():
    freeze = verified_policy()
    payload = json.load(sys.stdin)
    verify_projection(payload["rows"])
    if payload["model"] not in freeze["model_order"]:
        raise ValueError("Unregistered model")
    results = []
    for version in freeze["corpus_order"]:
        os.environ["POSTGRES_USER"] = "cdke_eval_" + version
        os.environ["POSTGRES_PASSWORD_FILE"] = os.environ["POSTGRES_EVAL_" + version.upper() + "_PASSWORD_FILE"]
        results.append(cell_runner.evaluate(payload["rows"], model=payload["model"], corpus=version))
    print(json.dumps(results, ensure_ascii=True))


if __name__ == "__main__":
    main()
