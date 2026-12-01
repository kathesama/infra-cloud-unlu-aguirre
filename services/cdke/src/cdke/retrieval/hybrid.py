"""Version-scoped pgvector and text retrieval fused by reciprocal rank."""

from __future__ import annotations

import math
import re

import httpx
import psycopg
from psycopg.rows import dict_row

from cdke.embeddings.profile import validate_unit_vector

RESULT_LIMIT = 20
BRANCH_LIMIT = 80
RRF_K = 60

_RECORD_FIELDS = (
    "id", "source_id", "source_url", "source_hash", "content_hash",
    "corpus_version", "content", "metadata",
)
_COLUMNS = ", ".join(_RECORD_FIELDS)
_SEARCH = f"""
WITH inputs AS (
    SELECT %s::vector AS vector, websearch_to_tsquery('spanish', %s) AS terms
), vectors AS (
    SELECT {_COLUMNS}, 1 - (embedding <=> vector) AS vector_score
    FROM corpus_records CROSS JOIN inputs
    WHERE corpus_version = ANY(%s) AND embedding IS NOT NULL
    ORDER BY embedding <=> vector, id
    LIMIT %s
), texts AS (
    SELECT {_COLUMNS}, 1 - (embedding <=> vector) AS vector_score,
           ts_rank_cd(lexical, terms) AS text_score
    FROM corpus_records CROSS JOIN inputs
    WHERE corpus_version = ANY(%s) AND lexical @@ terms
    ORDER BY text_score DESC, id
    LIMIT %s
)
SELECT 'vector' AS signal, vectors.*, NULL::real AS text_score, vector_score AS rank_score FROM vectors
UNION ALL
SELECT 'text' AS signal, texts.*, text_score AS rank_score FROM texts
ORDER BY signal, rank_score DESC, id
"""


class RetrievalUnavailable(RuntimeError):
    """The embedding or retrieval dependency failed."""


def allowed_versions(corpus_version, delta_version=None):
    if corpus_version not in {"v0", "v1"}:
        raise ValueError("Unsupported corpus version")
    if delta_version is None:
        return [corpus_version]
    if not re.fullmatch(rf"{corpus_version}-gap-[0-9a-f]{{12}}", delta_version):
        raise ValueError("Delta version does not belong to requested corpus")
    return [corpus_version, delta_version]


def fuse_rankings(vector_rows, text_rows, *, limit=RESULT_LIMIT, rrf_k=RRF_K):
    if not 1 <= limit <= RESULT_LIMIT or rrf_k < 1:
        raise ValueError("Invalid retrieval rank bounds")
    merged = {}
    for signal, rows in (("vector", vector_rows), ("text", text_rows)):
        seen = set()
        for rank, row in enumerate(rows, start=1):
            record_id = row["id"]
            if record_id in seen:
                raise ValueError("Rank input contains a duplicate record")
            seen.add(record_id)
            candidate = merged.get(record_id)
            if candidate is None:
                candidate = {field: row[field] for field in _RECORD_FIELDS}
                candidate.update(vector_rank=None, text_rank=None, vector_score=row.get("vector_score"),
                                 text_score=None, rrf_score=0.0)
                merged[record_id] = candidate
            elif any(candidate[key] != row[key] for key in _RECORD_FIELDS):
                raise ValueError("Rankings disagree on record provenance")
            score = row[f"{signal}_score"]
            if score is None or not math.isfinite(score):
                raise ValueError("Rank input contains an invalid score")
            candidate[f"{signal}_rank"] = rank
            candidate[f"{signal}_score"] = score
            candidate["rrf_score"] += 1.0 / (rrf_k + rank)
    return sorted(merged.values(), key=lambda candidate: (-candidate["rrf_score"], candidate["id"]))[:limit]


class PostgresHybridRetriever:
    def __init__(self, connection, embeddings):
        self.connection = connection
        self.embeddings = embeddings

    def search(self, question, *, corpus_version, limit=RESULT_LIMIT, delta_version=None):
        versions = allowed_versions(corpus_version, delta_version)
        if not 1 <= limit <= RESULT_LIMIT or not isinstance(question, str) or not question.strip():
            raise ValueError("Unsupported retrieval input")
        try:
            query, = self.embeddings.embed([question], input_type="query")
            validate_unit_vector(query)
        except (httpx.HTTPError, ValueError, TypeError, KeyError, OSError) as error:
            raise RetrievalUnavailable("E5 query embedding failed") from error

        vector = "[" + ",".join(str(value) for value in query) + "]"
        pool = min(limit * 4, BRANCH_LIMIT)
        try:
            with self.connection.cursor(row_factory=dict_row) as cursor:
                cursor.execute(_SEARCH, (vector, question, versions, pool, versions, pool))
                rows = cursor.fetchall()
            vectors = [row for row in rows if row["signal"] == "vector"]
            texts = [row for row in rows if row["signal"] == "text"]
            return fuse_rankings(vectors, texts, limit=limit)
        except (psycopg.Error, ValueError, OSError) as error:
            raise RetrievalUnavailable("PostgreSQL retrieval failed") from error
