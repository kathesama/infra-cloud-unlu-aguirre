"""Rebuild one sealed corpus version with the internal E5 service and PostgreSQL."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path

import psycopg
from psycopg.types.json import Jsonb

from cdke.embeddings.client import EmbeddingsClient
from cdke.embeddings.profile import DIMENSIONS, MAX_BATCH, MODEL_NAME, REVISION, validate_unit_vector

MAX_PROJECTION_BYTES = 16 * 1024 * 1024
UPSERT = """
INSERT INTO corpus_records(
    id, corpus_version, source_id, source_url, source_hash, content_hash, content, metadata, embedding
) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s::vector)
ON CONFLICT (id) DO UPDATE SET embedding=excluded.embedding
WHERE (corpus_records.corpus_version, corpus_records.source_id, corpus_records.source_url,
       corpus_records.source_hash, corpus_records.content_hash, corpus_records.content, corpus_records.metadata)
    = (excluded.corpus_version, excluded.source_id, excluded.source_url,
       excluded.source_hash, excluded.content_hash, excluded.content, excluded.metadata)
"""


def load_projection(path: Path, manifest, version):
    with gzip.open(path, "rb") as stream:
        data = stream.read(MAX_PROJECTION_BYTES + 1)
    if (
        len(data) > MAX_PROJECTION_BYTES or manifest["corpus_version"] != version
        or hashlib.sha256(data).hexdigest() != manifest["index_sha256"]
    ):
        raise ValueError("Projection differs from the approved corpus manifest")
    rows = [json.loads(line) for line in data.splitlines()]
    if not rows or len(rows) != manifest["record_count"] or len({row["id"] for row in rows}) != len(rows):
        raise ValueError("Unexpected corpus projection count or duplicate records")
    if any(
        row["corpus_version"] != version or not row["content"].strip()
        or hashlib.sha256(row["content"].encode()).hexdigest() != row["content_hash"]
        for row in rows
    ):
        raise ValueError("Unexpected corpus record version or identity")
    return rows


def rebuild(connection, embedder, rows, version, *, batch_size=MAX_BATCH):
    if not rows or any(row["corpus_version"] != version for row in rows):
        raise ValueError("An index run must rebuild exactly one corpus version")
    if not 1 <= batch_size <= MAX_BATCH:
        raise ValueError("Invalid E5 index batch size")

    encoded = []
    for start in range(0, len(rows), batch_size):
        batch = rows[start:start + batch_size]
        vectors = embedder.embed([row["content"] for row in batch], input_type="passage")
        for row, vector in zip(batch, vectors, strict=True):
            validate_unit_vector(vector)
            encoded.append((
                row["id"], version, row["source_id"], row["source_url"], row["source_hash"],
                row["content_hash"], row["content"], Jsonb(row["metadata"]),
                "[" + ",".join(str(value) for value in vector) + "]",
            ))

    with connection.transaction(), connection.cursor() as cursor:
        cursor.execute("SELECT pg_advisory_xact_lock(hashtext(%s))", (f"cdke-index:{version}",))
        cursor.executemany(UPSERT, encoded)
        if cursor.rowcount != len(rows):
            raise ValueError("Existing corpus rows differ from their sealed version")
        cursor.execute(
            """
            SELECT count(*), count(*) FILTER (WHERE vector_dims(embedding)=%s),
                   count(lexical), count(*) FILTER (WHERE id=ANY(%s))
            FROM corpus_records WHERE corpus_version=%s
            """,
            (DIMENSIONS, [row["id"] for row in rows], version),
        )
        if cursor.fetchone() != (len(rows),) * 4:
            raise ValueError("Stored vector and lexical counts differ from the sealed corpus")
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True, choices=("v0", "v1"))
    parser.add_argument("--projection", required=True, type=Path)
    parser.add_argument("--batch-size", type=int, default=16)
    args = parser.parse_args()
    manifest_path = Path("/app/corpus/manifests") / f"{args.version}.json"
    manifest = json.loads(manifest_path.read_bytes())
    rows = load_projection(args.projection, manifest, args.version)

    password = Path(os.environ["PGPASSWORD_FILE"]).read_text(encoding="utf-8").strip()
    embedder = EmbeddingsClient(os.environ["E5_URL"])
    try:
        with psycopg.connect(password=password, connect_timeout=5, autocommit=True) as connection:
            count = rebuild(connection, embedder, rows, args.version, batch_size=args.batch_size)
    finally:
        embedder.close()
    print(json.dumps({
        "corpus_version": args.version, "projection_sha256": manifest["index_sha256"],
        "embedded_rows": count, "dimensions": DIMENSIONS, "model": MODEL_NAME, "revision": REVISION,
    }))


if __name__ == "__main__":
    main()
