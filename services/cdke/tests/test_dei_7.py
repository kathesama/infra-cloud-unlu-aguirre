"""DEI-7 regression checks for corpus custody and enrichment outcomes."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import pytest

SOURCE_ROOT = Path(__file__).resolve().parents[1] / "src"
if SOURCE_ROOT.is_dir():
    sys.path.insert(0, str(SOURCE_ROOT))

from cdke.corpus.ckan import SourceUnavailable, canonical_bytes  # noqa: E402
from cdke.corpus.enrichment import enrich_gap  # noqa: E402
from cdke.corpus.materialize import materialize_index  # noqa: E402


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def source():
    snapshot = {
        "id": "fixture-id", "name": "fixture-name", "title": "Fixture CKAN",
        "private": False, "state": "active", "notes": "Descripción de prueba",
        "license_id": "Creative Commons Attribution 4.0", "license_title": "CC BY 4.0",
        "metadata_modified": "2026-11-22T09:03:01Z",
        "dataset_publisher_name": "Publicador de prueba",
    }
    return {
        "source_id": snapshot["id"], "source_name": snapshot["name"],
        "source_url": "https://datos.gob.ar/api/3/action/package_show?id=fixture-name",
        "license_id": snapshot["license_id"], "license_title": snapshot["license_title"],
        "metadata_modified": snapshot["metadata_modified"], "source_sha256": sha(canonical_bytes(snapshot)),
        "retrieved_at_utc": "2026-11-26T09:03:01Z", "eligible": True,
        "exclusion_reason": None, "snapshot": snapshot,
    }


def snapshot_files(tmp_path):
    snapshot = tmp_path / "ckan-fixture"
    (snapshot / "sources").mkdir(parents=True)
    record = source()
    raw = encoded(record)
    (snapshot / "sources" / "fixture-id.json").write_bytes(raw)
    entry = {
        key: record[key] for key in (
            "source_id", "source_name", "source_url", "license_id",
            "metadata_modified", "source_sha256", "eligible", "exclusion_reason",
        )
    }
    entry.update(relative_path="sources/fixture-id.json", file_sha256=sha(raw))
    manifest = {
        "schema_version": 1, "snapshot_id": snapshot.name, "catalog_sha256": "0" * 64,
        "catalog_count": 1, "source_count": 1, "eligible_count": 1,
        "failure_count": 0, "complete": True, "failures": [], "sources": [entry],
    }
    path = snapshot / "manifest.json"
    path.write_bytes(encoded(manifest))
    return snapshot, path, manifest


def test_ac02_rejects_ambiguous_source_identity_before_writing(tmp_path):
    snapshot, path, manifest = snapshot_files(tmp_path)
    manifest["sources"] *= 2
    manifest.update(catalog_count=2, source_count=2, eligible_count=2)
    path.write_bytes(encoded(manifest))
    with pytest.raises(ValueError, match="duplicate source"):
        materialize_index(source_manifest_path=path, snapshot_dir=snapshot, corpus_version="v0")
    assert not (snapshot / "indices").exists()


def test_ac02_replays_immutable_versions(tmp_path):
    snapshot, path, _ = snapshot_files(tmp_path)
    params = dict(source_manifest_path=path, snapshot_dir=snapshot)
    v0 = materialize_index(**params, corpus_version="v0")
    development = [
        {"answerable": True, "source_field": "dataset_publisher_name"},
        {"answerable": False, "source_field": "unapproved"},
        {"answerable": True, "source_field": "dataset_publisher_name"},
    ]
    v1 = materialize_index(**params, corpus_version="v1", development_questions=development)
    assert v0["record_count"] == 1
    assert v1["record_count"] == 2
    assert v1["enrichment_fields"] == ["dataset_publisher_name"]
    for manifest in (v0, v1):
        path_to_index = snapshot / manifest["relative_path"]
        assert sha(path_to_index.read_bytes()) == manifest["index_sha256"]
    assert materialize_index(**params, corpus_version="v1", development_questions=development) == v1
    v1_index = snapshot / v1["relative_path"]
    original = v1_index.read_bytes()
    with pytest.raises(ValueError, match="differs"):
        materialize_index(**params, corpus_version="v1", development_questions=[
            {"answerable": True, "source_field": "license_title"},
        ])
    assert v1_index.read_bytes() == original


class Store:
    def __init__(self):
        self.gap = {"id": "fixture-gap", "status": "open"}
        self.records = []
        self.failures = []

    def ensure_gap(self, question_hash, corpus_version):
        return self.gap

    def resolve_with_record(self, gap_id, record):
        self.records.append(record)
        self.gap["status"] = "resolved"
        return "resolved"

    def abstain(self, gap_id):
        self.gap["status"] = "abstained"
        return "abstained"

    def record_source_failure(self, gap_id, source_name):
        self.failures.append((gap_id, source_name))
        return "open"


class Reader:
    def __init__(self, outcome):
        self.outcome = outcome
        self.calls = 0

    def fetch(self, name):
        self.calls += 1
        if isinstance(self.outcome, Exception):
            raise self.outcome
        return self.outcome


def run_gap(reader, store, **opts):
    return enrich_gap(
        question="¿Quién publica el fixture?", source_name="fixture-name",
        source_field="dataset_publisher_name", corpus_version="v0",
        source_client=reader, gap_store=store, **opts,
    )


def test_ac03_value_error_is_not_authoritative_absence():
    reader, store = Reader(ValueError("invalid reader configuration")), Store()
    with pytest.raises(ValueError, match="invalid reader configuration"):
        run_gap(reader, store)
    assert store.gap["status"] == "open"
    assert not store.records


def test_ac03_replay_and_lineage():
    reader, store = Reader(source()), Store()
    first = run_gap(reader, store)
    replay = run_gap(reader, store)
    assert first["outcome"] == "resolved"
    assert replay == {
        "outcome": "already_resolved", "gap_id": first["gap_id"],
        "corpus_version": first["corpus_version"],
    }
    assert reader.calls == len(store.records) == 1
    result = store.records[0]
    assert result["metadata"]["parent_version"] == "v0"
    assert result["source_hash"] == source()["source_sha256"]
    assert result["content_hash"] == sha(result["content"].encode())


def test_ac03_retries_outage_and_blocks_final_input():
    reader, store = Reader(SourceUnavailable("timeout")), Store()
    assert run_gap(reader, store)["outcome"] == "source_failure"
    assert store.gap["status"] == "open"
    assert len(store.failures) == 1
    reader.outcome = {**source(), "snapshot": {"title": "No authorized fact"}}
    assert run_gap(reader, store, evaluation_mode="final")["outcome"] == "enrichment_disabled"
    assert reader.calls == 1
    assert run_gap(reader, store)["outcome"] == "abstained"
    assert run_gap(reader, store)["outcome"] == "already_abstained"
    assert not store.records
