"""Verify the original DEI-36 handoff and immutable DEI-9 measurement inputs."""

import hashlib
import json
from pathlib import Path

from protocol import read_splits

ROOT = Path(__file__).resolve().parent
FREEZE_SHA256 = "b9c916a3850e63d3ff694931b4a4615a52638c110937b00efb758a937ba6b329"
GUARDED_RUNNER_SHA256 = "be7abf0a8cd89d286a8e1708324ba0eb621d3704c974d83e40ccc455a45a89f3"
SEAL_SHA256 = "1aab06159f394d2c869f528818860f337ea10a15327f6866846a0c7bb2949896"
FINAL_SHA256 = "a23740167d73d23fa563bb6cd0f5765613cb18c47719652e66600c66035aab6e"
PROJECTION_SHA256 = "bfe53337a52ec998e2a4f889779ac04d08745c56dd0404e08ead360e7e73d0da"


def verified_bytes(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Frozen identity mismatch for {path.name}")
    return data


def verified_policy():
    freeze = json.loads(verified_bytes(ROOT / "freeze.json", FREEZE_SHA256))
    for name, file in {
        "judge_instructions": "judge-instructions.md",
        "measurement_code": "protocol.py", "sealed_rubric": "rubric.md",
        "sufficiency_policy": "sufficiency-policy.json",
    }.items():
        verified_bytes(ROOT / file, freeze["hashes"][name])
    verified_bytes(ROOT / "cell_runner.py", GUARDED_RUNNER_SHA256)
    return freeze


def private_directory(directory):
    directory = directory.resolve()
    if directory.is_relative_to(ROOT.parents[2]):
        raise ValueError("Restricted evaluation data belongs outside the repository")
    return directory


def read_frozen_input(directory):
    directory = private_directory(directory)
    seal = json.loads(verified_bytes(directory / "seal.json", SEAL_SHA256))
    development = (directory / "development.json").read_bytes()
    final = verified_bytes(directory / "final.json", FINAL_SHA256)
    return read_splits(development, final, seal["files_sha256"])[1]


def read_final_truth(path):
    return json.loads(verified_bytes(path, FINAL_SHA256))


def planned_rows(rows):
    return [{key: row[key] for key in ("id", "question", "answerable", "source_id")} for row in rows]


def verify_projection(rows):
    data = json.dumps(rows, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    if hashlib.sha256(data).hexdigest() != PROJECTION_SHA256:
        raise ValueError("Frozen final projection identity differs")
