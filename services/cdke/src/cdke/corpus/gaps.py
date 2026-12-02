"""Transactional PostgreSQL adapter for CKAN knowledge gaps."""

from __future__ import annotations

import hashlib

from psycopg.types.json import Jsonb


class DuplicateRequestId(ValueError):
    """An accepted write can only own one durable event for its request ID."""


class PostgresGapStore:
    def __init__(self, connection, *, request_id=None):
        self.connection = connection
        self.request_id = request_id

    def ensure_gap(self, question_hash: str, corpus_version: str) -> dict:
        identity = f"{question_hash}\n{corpus_version}".encode("ascii")
        lock_key = int.from_bytes(hashlib.sha256(identity).digest()[:8], "big", signed=True)
        with self.connection.transaction(), self.connection.cursor() as cursor:
            cursor.execute("SELECT pg_advisory_xact_lock(%s)", (lock_key,))
            cursor.execute(
                "SELECT id, status, source_id, evidence_hash FROM knowledge_gaps "
                "WHERE question_hash=%s AND corpus_version=%s ORDER BY created_at, id LIMIT 1",
                (question_hash, corpus_version),
            )
            row = cursor.fetchone()
            if row is None:
                cursor.execute(
                    "INSERT INTO knowledge_gaps (question_hash, corpus_version, status) "
                    "VALUES (%s,%s,'open') RETURNING id, status, source_id, evidence_hash",
                    (question_hash, corpus_version),
                )
                row = cursor.fetchone()
        return {"id": str(row[0]), "status": row[1], "source_id": row[2], "evidence_hash": row[3]}

    @staticmethod
    def _locked_gap(cursor, gap_id):
        cursor.execute(
            "SELECT status, question_hash, corpus_version FROM knowledge_gaps WHERE id=%s FOR UPDATE",
            (gap_id,),
        )
        row = cursor.fetchone()
        if row is None:
            raise ValueError("Knowledge gap is unavailable")
        return row

    def resolve_with_record(self, gap_id, record) -> str:
        with self.connection.transaction(), self.connection.cursor() as cursor:
            status, _, _ = self._locked_gap(cursor, gap_id)
            if status != "open":
                return "already_" + status
            cursor.execute(
                "INSERT INTO corpus_records "
                "(id,corpus_version,source_id,source_url,source_hash,content_hash,content,metadata) "
                "VALUES (%s,%s,%s,%s,%s,%s,%s,%s)",
                (record["id"], record["corpus_version"], record["source_id"], record["source_url"],
                 record["source_hash"], record["content_hash"], record["content"], Jsonb(record["metadata"])),
            )
            cursor.execute(
                "UPDATE knowledge_gaps SET status='resolved',source_id=%s,evidence_hash=%s,"
                "resolved_at=now() WHERE id=%s",
                (record["source_id"], record["source_hash"], gap_id),
            )
        return "resolved"

    def abstain(self, gap_id) -> str:
        with self.connection.transaction(), self.connection.cursor() as cursor:
            status, _, _ = self._locked_gap(cursor, gap_id)
            if status != "open":
                return "already_" + status
            cursor.execute("UPDATE knowledge_gaps SET status='abstained',resolved_at=now() WHERE id=%s", (gap_id,))
        return "abstained"

    def record_request_event(self, question_hash, corpus_version, profile, outcome, *, error_type=None,
                             fallback_request_id=None):
        identifier = self.request_id if self.request_id is not None else fallback_request_id
        inserted = self.connection.execute(
            "INSERT INTO request_events "
            "(request_id,question_hash,corpus_version,inference_profile,outcome,error_type) "
            "VALUES (%s,%s,%s,%s,%s,%s) ON CONFLICT (request_id) DO NOTHING",
            (identifier, question_hash, corpus_version, profile, outcome, error_type),
        )
        if self.request_id is not None and inserted.rowcount != 1:
            raise DuplicateRequestId("X-Request-ID already identifies a committed request")

    def record_source_failure(self, gap_id, source_name) -> str:
        with self.connection.transaction(), self.connection.cursor() as cursor:
            status, question_hash, corpus_version = self._locked_gap(cursor, gap_id)
            if status != "open":
                return "already_" + status
            source_ref = hashlib.sha256(source_name.encode()).hexdigest()
            self.record_request_event(
                question_hash, corpus_version, "ckan", "source_failure", error_type="ckan_unavailable",
                fallback_request_id=f"ckan-source-failure:{gap_id}:{source_ref}",
            )
        return "open"
