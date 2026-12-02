"""Frozen DEI-9 measurement and sealed evaluation validation."""
from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections import Counter
from fractions import Fraction
from statistics import median

SEED = 20261201
PILOT_LIMIT = 3
MIN_KAPPA = 0.61
KS = (1, 5, 10, 20)
DIMENSIONS = ("factual_accuracy", "source_grounding", "abstention", "clarity")
WEIGHTS = (4, 3, 2, 1)
REQUIRED_METADATA = (
    "run_id", "config_version", "application", "backend", "prompt_sha256",
    "protocol_sha256", "rubric_sha256", "embedding", "model", "runtime",
    "driver", "quantization", "corpus", "index", "parameters",
    "tokenizer", "template", "retrieval", "context", "judges", "seed",
)


def normalized(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


def read_splits(development_bytes, final_bytes, seals):
    datasets = []
    for name, data, counts in (
        ("development.json", development_bytes, (24, 16)),
        ("final.json", final_bytes, (25, 20)),
    ):
        if hashlib.sha256(data).hexdigest() != seals[name]:
            raise ValueError(f"Seal mismatch for {name}")
        rows = json.loads(data)
        if (len(rows), sum(row["answerable"] is True for row in rows)) != counts:
            raise ValueError("Unexpected sealed split size")
        if len({row["id"] for row in rows}) != counts[0]:
            raise ValueError("Duplicate sealed question ID")
        if any(type(row["answerable"]) is not bool or bool(row["source_id"]) != row["answerable"] for row in rows):
            raise ValueError("Inconsistent sealed answerability")
        datasets.append(rows)

    development, final = datasets
    for key in ("id", "question", "source_id"):
        identities = [{normalized(str(row[key])) for row in rows if row[key]} for rows in datasets]
        if identities[0] & identities[1]:
            raise ValueError(f"Development/final overlap in {key}")
    return development, final


def retrieval_metrics(rows, ranks):
    if len(rows) != 25 or len(ranks) != len(rows):
        raise ValueError("Final retrieval requires every assigned query")
    relevant_ranks = [rank for row, rank in zip(rows, ranks, strict=True) if row["answerable"]]
    if len(relevant_ranks) != 20 or any(rank is not None and not 1 <= rank <= KS[-1] for rank in relevant_ranks):
        raise ValueError("Unexpected answerable denominator or retrieval rank")
    return {
        "answerable": len(relevant_ranks),
        **{f"hit_at_{k}": sum(rank is not None and rank <= k for rank in relevant_ranks) / len(relevant_ranks) for k in KS},
        "mrr": float(sum(Fraction(1, rank) for rank in relevant_ranks if rank is not None) / len(relevant_ranks)),
    }


def ordinal(scores):
    if len(scores) != len(WEIGHTS) or any(type(score) is not int or not 0 <= score <= 4 for score in scores):
        raise ValueError("Rubric dimensions require four integers in 0..4")
    weighted = sum(score * weight for score, weight in zip(scores, WEIGHTS, strict=True))
    return (weighted + 5) // 10


def judge_scores(ids, rows):
    expected = set(ids)
    scores = {}
    for row in rows:
        identity = row["id"]
        if identity in scores or identity not in expected:
            raise ValueError("Judge scores have a missing or duplicate ID")
        rationale = row["rationale"]
        if len(rationale) != len(DIMENSIONS) or any(not isinstance(item, str) or not item.strip() for item in rationale):
            raise ValueError("Each rubric dimension requires its rationale")
        scores[identity] = {**row, "overall": ordinal(row["scores"])}
    if scores.keys() != expected:
        raise ValueError("Judge scores have a missing or duplicate ID")
    return scores


def weighted_kappa(first, second):
    if len(first) != len(second) or not first or any(type(x) is not int or not 0 <= x <= 4 for x in (*first, *second)):
        raise ValueError("Weighted kappa requires paired 0..4 ordinal scores")
    left, right = Counter(first), Counter(second)
    observed = sum((a - b) ** 2 for a, b in zip(first, second, strict=True))
    expected = sum((a - b) ** 2 * n * m for a, n in left.items() for b, m in right.items())
    return float(1 - Fraction(observed * len(first), expected)) if expected else None


def finite_latency(samples):
    values = sorted(samples)
    if not values:
        return None
    return {"p50": median(values), "p95": values[(95 * len(values) + 99) // 100 - 1], "max": values[-1]}


def check_metadata(metadata):
    absent = [key for key in REQUIRED_METADATA if key not in metadata or metadata[key] in (None, "", {}, [])]
    if absent:
        raise ValueError("Incomplete metadata: " + ", ".join(absent))
    for key in ("prompt_sha256", "protocol_sha256", "rubric_sha256"):
        if not re.fullmatch(r"[0-9a-f]{64}", metadata[key]):
            raise ValueError("Invalid metadata digest " + key)
    if len(metadata["judges"]) != 2 or metadata["seed"] != SEED:
        raise ValueError("Invalid metadata judge identity or registered seed")
    return metadata
