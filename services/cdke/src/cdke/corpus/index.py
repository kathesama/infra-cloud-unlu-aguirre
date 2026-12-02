"""Deterministic local CKAN corpus normalization and chunk identities."""

from __future__ import annotations

import hashlib
import unicodedata


FIELD_LABELS = {
    "dataset_publisher_name": "Publisher",
    "dataset_accrualPeriodicity": "Update periodicity",
    "license_title": "License",
}


def _normalize(text: str) -> str:
    return " ".join(unicodedata.normalize("NFC", text).split())


def _hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def chunk_text(text, *, max_words=120, overlap_words=20):
    if max_words < 1 or overlap_words < 0 or overlap_words >= max_words:
        raise ValueError("Invalid CKAN chunk bounds")
    words = _normalize(text).split()
    if not words:
        return []
    step = max_words - overlap_words
    return [" ".join(words[start:start + max_words]) for start in range(0, len(words), step)
            if start == 0 or start + overlap_words < len(words)]


def enrichment_fields_from_development(questions):
    fields = []
    for question in questions:
        if not question.get("answerable"):
            continue
        field = question.get("source_field")
        if field not in FIELD_LABELS:
            raise ValueError("Development question names an unauthorized metadata field")
        if field not in fields:
            fields.append(field)
    return tuple(fields)


def build_records(sources, *, corpus_version, enrichment_fields=()):
    if corpus_version not in {"v0", "v1"}:
        raise ValueError("Unknown corpus version")
    if corpus_version == "v0" and enrichment_fields:
        raise ValueError("v0 cannot include development-driven enrichment")
    if any(field not in FIELD_LABELS for field in enrichment_fields):
        raise ValueError("Unknown enrichment field")
    records = {}
    for source in sorted(sources, key=lambda row: row["source_id"]):
        if not source["eligible"]:
            continue
        snapshot = source["snapshot"]
        title = _normalize(snapshot["title"])
        note = _normalize(snapshot.get("notes") or "")
        base = f"Dataset: {title}" + (f" Description: {note}" if note else "")
        entries = [(f"base:{index}", chunk) for index, chunk in enumerate(chunk_text(base))]
        for field in enrichment_fields:
            value = snapshot.get(field)
            if isinstance(value, str) and value.strip():
                entries.append((field, f"Dataset: {title}. {FIELD_LABELS[field]}: {_normalize(value)}"))
        for kind, content in entries:
            content_hash = _hash(content)
            record_id = _hash(f"{corpus_version}\n{source['source_id']}\n{kind}\n{content_hash}")
            records[record_id] = {
                "id": record_id, "corpus_version": corpus_version,
                "source_id": source["source_id"], "source_url": source["source_url"],
                "source_hash": source["source_sha256"], "content_hash": content_hash,
                "content": content,
                "metadata": {"source_name": source["source_name"], "title": title,
                             "license_id": source["license_id"],
                             "metadata_modified": source["metadata_modified"], "kind": kind},
            }
    return [records[key] for key in sorted(records)]
