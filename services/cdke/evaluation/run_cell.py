"""Validate the sealed splits locally and launch the frozen cell runner in GKE."""

import argparse
import json
import subprocess
from pathlib import Path

from sealed_inputs import planned_rows, private_directory, read_frozen_input, verified_policy, verify_projection


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sealed_directory", type=Path)
    parser.add_argument("--check-only", action="store_true")
    parser.add_argument("--model")
    parser.add_argument("--kubeconfig", type=Path)
    parser.add_argument("--context")
    parser.add_argument("--runtime-receipt", type=Path)
    parser.add_argument("--output-directory", type=Path)
    args = parser.parse_args()
    freeze = verified_policy()
    rows = planned_rows(read_frozen_input(args.sealed_directory))
    verify_projection(rows)
    if args.check_only:
        print("Verified the registered DEI-9 freeze and both sealed splits.")
        return
    if (args.model not in freeze["model_order"]
            or not all((args.kubeconfig, args.context, args.runtime_receipt, args.output_directory))):
        parser.error("A frozen model, explicit GKE context, runtime receipt and private output are required")
    output = private_directory(args.output_directory) / f"{args.model}.cells.private.json"
    if output.exists():
        raise ValueError("Existing final cell receipt cannot be replaced")
    runtime = json.loads(args.runtime_receipt.read_bytes())
    if (runtime["model"] != args.model or runtime["gpu"]["device"] != "NVIDIA GeForce RTX 5090"
            or runtime["gpu"]["visible_count"] != 1):
        raise ValueError("Runtime receipt differs from the approved hardware or model")
    command = ["kubectl", "--kubeconfig", str(args.kubeconfig.resolve()), "--context", args.context,
               "-n", "cdke", "exec", "-i", "deployment/cdke-api", "-c", "api", "--",
               "python", "-B", "/app/evaluation/run_sealed_cell.py"]
    completed = subprocess.run(command, capture_output=True, timeout=2100,
                               input=json.dumps({"model": args.model, "rows": rows}).encode())
    if completed.returncode:
        raise RuntimeError("The sealed GKE cell runner failed. Inspect restricted operator logs.")
    cells = json.loads(completed.stdout)
    with output.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump({**runtime, "cells": cells}, handle, ensure_ascii=True)
    print("Restricted cell receipt written.")


if __name__ == "__main__":
    main()
