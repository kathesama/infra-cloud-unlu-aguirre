"""Derive the frozen sufficiency threshold from sealed development only."""

from __future__ import annotations

import hashlib
import json

from cdke.retrieval.sufficiency import decide_sufficiency, field_value, normalized

DEVELOPMENT_SHA256 = "6410a52795b158b8c4bde9a8d9d27b914ebfe8f686bb02152b399d4f51800c6a"
CORPORA = ("v0", "v1")


def load_development(path):
    if path.name != "development.json" or path.is_symlink():
        raise ValueError("Calibration requires the sealed development input")
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != DEVELOPMENT_SHA256:
        raise ValueError("Calibration input differs from the development seal")
    rows = json.loads(raw)
    if len(rows) != 24 or sum(row["answerable"] is True for row in rows) != 16:
        raise ValueError("Unexpected sealed development split")
    return rows


def collect(retriever, development):
    return {
        version: [retriever.search(row["question"], corpus_version=version) for row in development]
        for version in CORPORA
    }


def select_threshold(development, rankings):
    def measure(threshold):
        summaries = {}
        for version in CORPORA:
            correct = false = unanswered = 0
            for truth, candidates in zip(development, rankings[version], strict=True):
                result = decide_sufficiency(truth["question"], candidates, corpus_version=version, threshold=threshold)
                if result["status"] == "insufficient_evidence":
                    unanswered += 1
                    continue
                selected = next(row for row in candidates if row["id"] == result["record_id"])
                accepted = (
                    truth["answerable"] is True and result["source_id"] == truth["source_id"]
                    and result["field"] == truth["source_field"]
                    and normalized(field_value(selected, result["field"])) == normalized(truth["expected_answer"])
                )
                correct += int(accepted)
                false += int(not accepted)
            summaries[version] = {
                "correct_acceptances": correct, "false_acceptances": false,
                "abstentions": unanswered,
            }
        return summaries

    best = None
    for step in range(1001):
        threshold = step / 1000
        summary = measure(threshold)
        if any(value["false_acceptances"] for value in summary.values()):
            continue
        total = sum(value["correct_acceptances"] for value in summary.values())
        candidate = (total, threshold)
        if best is None or candidate > best[0]:
            best = candidate, summary
    if best is None or best[0][0] == 0:
        raise ValueError("Development calibration found no supported threshold")
    return best[0][1], best[1]
