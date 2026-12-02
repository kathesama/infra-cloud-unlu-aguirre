"""Materialize immutable CKAN corpus versions from retained metadata."""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
from pathlib import Path

from cdke.corpus.ckan import canonical_bytes, package_url
from cdke.corpus.index import build_records, enrichment_fields_from_development


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _json_bytes(value: object) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def _check_exact(path: Path, data: bytes) -> None:
    if path.is_symlink() or (path.exists() and path.read_bytes() != data):
        raise ValueError(f"Existing corpus artifact differs: {path.name}")


def _write_exact(path: Path, data: bytes) -> None:
    _check_exact(path, data)
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temporary:
        temporary.write(data)
    staging = Path(temporary.name)
    try:
        # Atomic create without replacing a concurrent writer's artifact.
        try:
            os.link(staging, path)
        except FileExistsError:
            _check_exact(path, data)
    finally:
        staging.unlink(missing_ok=True)


def _verified_sources(manifest: dict, snapshot_dir: Path) -> list[dict]:
    entries = manifest["sources"]
    if (
        manifest["schema_version"] != 1
        or manifest["complete"] is not True
        or manifest["failure_count"] != 0
        or manifest["failures"]
        or manifest["source_count"] != len(entries)
        or manifest["catalog_count"] != len(entries)
        or manifest["eligible_count"] != sum(row["eligible"] is True for row in entries)
        or not entries
    ):
        raise ValueError("Source snapshot is incomplete or counts do not match")
    for field in ("source_id", "source_name", "relative_path"):
        if len({entry[field] for entry in entries}) != len(entries):
            raise ValueError(f"Manifest has duplicate source identity: {field}")

    sources = []
    metadata_fields = (
        "source_id", "source_name", "source_url", "license_id", "metadata_modified",
        "source_sha256", "eligible", "exclusion_reason",
    )
    for entry in entries:
        path = (snapshot_dir / entry["relative_path"]).resolve()
        expected_path = snapshot_dir / "sources" / f"{entry['source_id']}.json"
        if not path.is_relative_to(snapshot_dir / "sources") or path != expected_path:
            raise ValueError("Source file escapes its approved snapshot path")
        data = path.read_bytes()
        if _sha256(data) != entry["file_sha256"]:
            raise ValueError("Retained source file hash mismatch")
        record = json.loads(data)
        if (
            any(record[key] != entry[key] for key in metadata_fields)
            or _sha256(canonical_bytes(record["snapshot"])) != entry["source_sha256"]
            or entry["source_url"] != package_url(entry["source_name"])
            or not record["retrieved_at_utc"]
        ):
            raise ValueError("Retained CKAN source hash or identity mismatch")
        sources.append(record)
    return sources


def materialize_index(
    *, source_manifest_path, snapshot_dir, corpus_version, development_questions=None,
    output_dir=None, expected_manifest=None,
):
    if corpus_version not in {"v0", "v1"}:
        raise ValueError("Unknown corpus version")
    if corpus_version == "v1" and development_questions is None:
        raise ValueError("v1 requires the development questions")
    if corpus_version == "v0" and development_questions is not None:
        raise ValueError("v0 must not use development questions")

    snapshot_dir = Path(snapshot_dir).resolve()
    manifest_bytes = Path(source_manifest_path).read_bytes()
    source_manifest = json.loads(manifest_bytes)
    if source_manifest["snapshot_id"] != snapshot_dir.name:
        raise ValueError("Source manifest names a different snapshot directory")
    if expected_manifest is not None and _sha256(manifest_bytes) != expected_manifest["source_manifest_sha256"]:
        raise ValueError("Source manifest differs from the approved version")
    sources = _verified_sources(source_manifest, snapshot_dir)

    fields = enrichment_fields_from_development(development_questions) if corpus_version == "v1" else ()
    if corpus_version == "v1" and not fields:
        raise ValueError("No development-driven enrichment fields")
    records = build_records(sources, corpus_version=corpus_version, enrichment_fields=fields)
    index_bytes = b"".join(canonical_bytes(record) for record in records)
    relative_path = f"indices/{corpus_version}.jsonl"
    result = {
        "schema_version": 1,
        "corpus_version": corpus_version,
        "source_snapshot_id": source_manifest["snapshot_id"],
        "source_manifest_sha256": _sha256(manifest_bytes),
        "catalog_sha256": source_manifest["catalog_sha256"],
        "eligible_source_count": source_manifest["eligible_count"],
        "record_count": len(records),
        "relative_path": relative_path,
        "index_sha256": _sha256(index_bytes),
        "normalization_version": 1,
        "enrichment_fields": list(fields),
        "development_sha256": _sha256(_json_bytes(development_questions)) if development_questions is not None else None,
    }
    if expected_manifest is not None and result != expected_manifest:
        raise ValueError("Materialized corpus differs from the approved version")

    destination = Path(output_dir).resolve() if output_dir is not None else snapshot_dir
    index_path = destination / relative_path
    version_path = index_path.with_suffix(".manifest.json")
    if index_path.parent.is_symlink() or not index_path.resolve().is_relative_to(destination):
        raise ValueError("Corpus index escapes the output directory")
    version_bytes = _json_bytes(result)
    _check_exact(version_path, version_bytes)
    _write_exact(index_path, index_bytes)
    _write_exact(version_path, version_bytes)
    return result
