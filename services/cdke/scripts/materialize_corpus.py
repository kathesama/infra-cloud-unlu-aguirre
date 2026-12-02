"""Rebuild an approved CKAN corpus version from its retained, read-only input."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]



def development_input(path: Path | None, expected_hash: str | None):
    if expected_hash is None:
        if path is not None:
            raise ValueError("v0 must not read a development file")
        return None
    if path is None or path.resolve().name != "development.json":
        raise ValueError("v1 requires the sealed DEI-36 development input")
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected_hash:
        raise ValueError("Development questions differ from the DEI-36 seal")
    rows = json.loads(data)
    if len(rows) != 24 or sum(row["answerable"] is True for row in rows) != 16:
        raise ValueError("Unexpected development split")
    return rows


def main() -> int:
    sys.path.insert(0, str(ROOT / "src"))
    from cdke.corpus.materialize import materialize_index

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--version", choices=("v0", "v1"), required=True)
    parser.add_argument("--development", type=Path)
    args = parser.parse_args()
    expected_path = ROOT / "corpus" / "manifests" / f"{args.version}.json"
    expected = json.loads(expected_path.read_bytes())
    if args.output_dir.resolve().is_relative_to(args.snapshot_dir.resolve()):
        raise ValueError("Choose an output directory outside the retained snapshot")
    development = development_input(args.development, expected["development_sha256"])
    output = materialize_index(
        source_manifest_path=args.snapshot_dir / "manifest.json", snapshot_dir=args.snapshot_dir,
        corpus_version=args.version, development_questions=development, output_dir=args.output_dir,
        expected_manifest=expected,
    )
    print(json.dumps({key: output[key] for key in (
        "corpus_version", "record_count", "eligible_source_count", "index_sha256",
    )}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
