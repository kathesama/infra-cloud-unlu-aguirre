"""Bounded knowledge-gap enrichment from the authorized CKAN catalog."""

from __future__ import annotations

import hashlib

from cdke.corpus.ckan import SourceNotFound, SourceUnavailable
from cdke.corpus.index import FIELD_LABELS, _normalize


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def _completed(status, gap_id, new_version):
    status = status.removeprefix("already_")
    result = {"outcome": "already_" + status, "gap_id": gap_id}
    if status == "resolved":
        result["corpus_version"] = new_version
    return result


def enrich_gap(
    *, question, source_name, source_field, corpus_version, source_client, gap_store,
    evaluation_mode="online",
):
    if evaluation_mode == "final":
        return {"outcome": "enrichment_disabled"}
    if evaluation_mode not in {"online", "development"}:
        raise ValueError("Unknown enrichment mode")
    if corpus_version not in {"v0", "v1"} or source_field not in FIELD_LABELS:
        raise ValueError("Unapproved parent version or source field")
    normalized_question = _normalize(question).casefold()
    if not normalized_question or len(normalized_question) > 2000:
        raise ValueError("Question is empty or too long")
    question_hash = _sha256(normalized_question)
    new_version = f"{corpus_version}-gap-{question_hash[:12]}"
    gap = gap_store.ensure_gap(question_hash, corpus_version)
    gap_id = gap["id"]
    if gap["status"] in {"resolved", "abstained"}:
        return _completed(gap["status"], gap_id, new_version)
    if gap["status"] != "open":
        raise ValueError("Unexpected knowledge gap status")

    try:
        source = source_client.fetch(source_name)
    except SourceNotFound:
        source = None
    except SourceUnavailable:
        status = gap_store.record_source_failure(gap_id, source_name)
        return {"outcome": "source_failure", "gap_id": gap_id} if status == "open" else _completed(status, gap_id, new_version)

    value = source["snapshot"].get(source_field) if source and source["eligible"] else None
    if not isinstance(value, str) or not value.strip():
        status = gap_store.abstain(gap_id)
        return {"outcome": "abstained", "gap_id": gap_id} if status == "abstained" else _completed(status, gap_id, new_version)

    title = _normalize(source["snapshot"]["title"])
    content = f"Dataset: {title}. {FIELD_LABELS[source_field]}: {_normalize(value)}"
    if len(content) > 800:
        status = gap_store.record_source_failure(gap_id, source_name)
        return {"outcome": "source_failure", "gap_id": gap_id} if status == "open" else _completed(status, gap_id, new_version)
    content_hash = _sha256(content)
    record_id = _sha256(f"{new_version}\n{source['source_id']}\n{source_field}\n{content_hash}")
    record = {
        "id": record_id, "corpus_version": new_version,
        "source_id": source["source_id"], "source_url": source["source_url"],
        "source_hash": source["source_sha256"], "content_hash": content_hash,
        "content": content,
        "metadata": {
            "parent_version": corpus_version, "field": source_field, "title": title,
            "kind": source_field, "license_id": source["license_id"],
            "metadata_modified": source["metadata_modified"], "retrieved_at_utc": source["retrieved_at_utc"],
        },
    }
    status = gap_store.resolve_with_record(gap_id, record)
    if status != "resolved":
        return _completed(status, gap_id, new_version)
    return {"outcome": "resolved", "gap_id": gap_id,
            "corpus_version": new_version, "record_id": record_id}
