"""Decide sufficiency from exact CKAN field evidence and cosine similarity."""

from __future__ import annotations

import math
import re
import unicodedata

from cdke.corpus.index import FIELD_LABELS

_QUOTED_TITLE = re.compile(r'["“]([^"”]+)["”]')
_FIELD_HINTS = {
    "dataset_publisher_name": re.compile(r"\b(?:publishes|publisher|publica|publicador)\b"),
    "dataset_accrualPeriodicity": re.compile(r"\b(?:periodicity|frecuencia|periodicidad)\b"),
    "license_title": re.compile(r"\b(?:licencia|license)\b"),
}


def allowed_versions(corpus_version, delta_version=None):
    if corpus_version not in {"v0", "v1"}:
        raise ValueError("Unsupported corpus version")
    if delta_version is None:
        return [corpus_version]
    if not re.fullmatch(rf"{corpus_version}-gap-[0-9a-f]{{12}}", delta_version):
        raise ValueError("Delta version does not belong to requested corpus")
    return [corpus_version, delta_version]


def normalized(value):
    return " ".join(unicodedata.normalize("NFC", value).casefold().split())


def extract_target(question):
    titles = _QUOTED_TITLE.findall(question)
    return normalized(titles[0]) if len(titles) == 1 and titles[0].strip() else None


def extract_field(question):
    text = normalized(_QUOTED_TITLE.sub(" ", question))
    fields = [field for field, hint in _FIELD_HINTS.items() if hint.search(text)]
    return fields[0] if len(fields) == 1 else None


def field_value(candidate, field):
    metadata = candidate["metadata"]
    title = metadata.get("title", "")
    prefix = f"Dataset: {title}. {FIELD_LABELS[field]}: "
    if metadata.get("kind") != field or not candidate["content"].startswith(prefix):
        return None
    return candidate["content"][len(prefix):].strip() or None


def decide_sufficiency(question, candidates, *, corpus_version, threshold, delta_version=None):
    versions = allowed_versions(corpus_version, delta_version)
    if not 0 <= threshold <= 1:
        raise ValueError("Invalid similarity threshold")
    if any(candidate["corpus_version"] not in versions for candidate in candidates):
        raise ValueError("Candidate corpus version differs from requested corpus")

    target, field = extract_target(question), extract_field(question)
    if not target or not field:
        return {"status": "insufficient_evidence", "reason": "unresolved_question_target"}
    for row in candidates:
        score = row.get("vector_score")
        if (
            score is not None and math.isfinite(score) and score >= threshold
            and normalized(row["metadata"].get("title", "")) == target
            and field_value(row, field) is not None
        ):
            return {
                "status": "sufficient", "source_id": row["source_id"], "record_id": row["id"],
                "corpus_version": row["corpus_version"], "field": field, "vector_score": score,
            }
    return {"status": "insufficient_evidence", "reason": "no_supported_field_evidence"}
