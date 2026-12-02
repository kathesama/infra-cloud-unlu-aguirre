"""Compose the CDKE use case with PostgreSQL, CPU E5, CKAN and the generation gateway."""
from __future__ import annotations

import hashlib
import json
import logging
import os
from contextlib import closing
from datetime import timedelta
from pathlib import Path

import httpx
import psycopg

from cdke.api.main import create_app
from cdke.corpus.ckan import CkanClient
from cdke.corpus.enrichment import enrich_gap
from cdke.corpus.gaps import PostgresGapStore
from cdke.embeddings.client import EmbeddingsClient
from cdke.embeddings.profile import MODEL_ID, REVISION, validate_unit_vector
from cdke.gateway.client import GatewayClient
from cdke.orchestration.flow import BackendUnavailable, SourceLookupUnavailable, run_flow
from cdke.request_deadline import PersistenceOutcomeUnknown, deadline, time_left
from cdke.retrieval.budget import MODEL_ALIASES, PromptBudget, load_token_counters
from cdke.retrieval.hybrid import BRANCH_LIMIT, RESULT_LIMIT, RRF_K, PostgresHybridRetriever
from cdke.retrieval.sufficiency import extract_field, extract_target, normalized

ROOT = Path("/app")
GATEWAY_ORIGIN = "https://cdke-api.kathesama.ar"
FIXTURE_ORIGIN = "http://cdke-generation-stub:8080"
CATALOG_SHA256 = "f0e4450e1695121b48863089ac3cac0ab0021018694195d95865ace140805bb2"
LOGGER = logging.getLogger("uvicorn.error")


def delta_index(connection, embedder, version):
    rows = connection.execute(
        "SELECT id, content FROM corpus_records WHERE corpus_version=%s AND embedding IS NULL ORDER BY id",
        (version,),
    ).fetchall()
    if not rows:
        return
    if len(rows) != 1:
        raise BackendUnavailable("Unexpected enrichment index size")
    record_id, content = rows[0]
    try:
        vector, = embedder.embed([content], input_type="passage")
        validate_unit_vector(vector)
    except (httpx.HTTPError, OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        raise BackendUnavailable("E5 enrichment dependency unavailable") from exc
    connection.execute(
        "UPDATE corpus_records SET embedding=%s::vector WHERE id=%s AND corpus_version=%s AND embedding IS NULL",
        ("[" + ",".join(str(number) for number in vector) + "]", record_id, version),
    )


PERSISTENCE_RESERVE_S = 0.250


def commit_prediction(connection, deadline_at):
    # Submit the clock check and COMMIT together. A failed check halts the PostgreSQL message.
    with psycopg.ClientCursor(connection) as cursor:
        cursor.execute(
            """
            DO $prediction$
            BEGIN
                IF clock_timestamp() >= %s THEN
                    RAISE EXCEPTION 'Prediction deadline expired' USING ERRCODE = '57014';
                END IF;
            END;
            $prediction$;
            COMMIT
            """,
            (deadline_at,),
        )


def persist_prediction(connection, deadline_at):
    current = deadline.get()
    if current is not None:
        current.start_commit(PERSISTENCE_RESERVE_S)
    try:
        commit_prediction(connection, deadline_at)
    except (psycopg.Error, OSError) as exc:
        if isinstance(exc, psycopg.Error):
            code = exc.sqlstate
            severity = exc.diag.severity_nonlocalized
            if (code and code != "40003" and not code.startswith(("08", "57P"))
                    and severity not in {"FATAL", "PANIC"}):
                if current is not None:
                    current.reject_commit()
                raise
        raise PersistenceOutcomeUnknown("PostgreSQL commit could not be confirmed") from exc


def compose_predict(connect, embedder, source, gateway, budget, instructions, threshold, *, connect_evaluator=None):
    names = {}
    for row in source.catalog.values():
        title = normalized(row["title"])
        names[title] = row["name"] if title not in names else None

    def predict(*, question, corpus_version, model, request_id, evaluation_mode):
        question_hash = hashlib.sha256(normalized(question).encode()).hexdigest()
        connection_factory = connect if not evaluation_mode or connect_evaluator is None else (
            lambda: connect_evaluator(corpus_version)
        )
        with closing(connection_factory()) as connection:
            connection.read_only = evaluation_mode
            commit_by = None
            if not evaluation_mode:
                observed_db_time = connection.execute("SELECT clock_timestamp()").fetchone()[0]
                commit_by = observed_db_time + timedelta(seconds=time_left(60))
            gap_store = PostgresGapStore(connection, request_id=request_id)

            def enrich(*, question, corpus_version):
                name, field = names.get(extract_target(question)), extract_field(question)
                if name and field:
                    return enrich_gap(question=question, source_name=name, source_field=field,
                                      corpus_version=corpus_version, source_client=source, gap_store=gap_store)
                gap = gap_store.ensure_gap(question_hash, corpus_version)
                status = gap_store.abstain(gap["id"])
                if status == "already_resolved":
                    return {"outcome": status, "gap_id": gap["id"],
                            "corpus_version": f"{corpus_version}-gap-{question_hash[:12]}"}
                return {"outcome": status, "gap_id": gap["id"]}

            # The outer transaction rolls back new gap and index writes on backend or model failure.
            lookup_failure = None
            try:
                result = run_flow(
                    question, corpus_version=corpus_version, model=model, request_id=request_id,
                    retriever=PostgresHybridRetriever(connection, embedder), threshold=threshold,
                    enrich=enrich, index_delta=lambda version: delta_index(connection, embedder, version),
                    generate=gateway.generate, budget=budget, instructions=instructions,
                    allow_enrichment=not evaluation_mode,
                )
            except SourceLookupUnavailable as exc:
                # Commit the genuine gap and CKAN failure together. Other failures roll back.
                lookup_failure = exc
            if not evaluation_mode and lookup_failure is None:
                connection.execute(
                    "INSERT INTO request_events (request_id,question_hash,corpus_version,inference_profile,outcome) "
                    "VALUES (%s,%s,%s,%s,%s) ON CONFLICT (request_id) DO NOTHING",
                    (request_id, question_hash, corpus_version, model, result["outcome"]),
                )
            time_left(60)
            if commit_by is not None:
                persist_prediction(connection, commit_by)
        if lookup_failure is not None:
            raise lookup_failure
        event = {"event": "cdke_prediction", "request_id": request_id, "corpus_version": corpus_version,
                 "model": model, "outcome": result["outcome"]}
        if result.get("generation"):
            event["generation"] = result["generation"]
        LOGGER.info("%s", json.dumps(event, sort_keys=True))
        return result

    return predict


def checked_bytes(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError("CDKE configuration identity differs")
    return data


def credential(env, name):
    value = Path(env[name]).read_text(encoding="utf-8").strip()
    if not value:
        raise ValueError("Empty CDKE credential")
    return value


def build_app():
    env = os.environ
    root = Path(env.get("CDKE_ROOT", str(ROOT)))
    policy = json.loads((root / "evaluation/sufficiency-policy.json").read_bytes())
    profile_path = root / "models/generation-tokenizers.json"
    instructions = checked_bytes(root / "prompts/answer-v1.txt", policy["prompt_sha256"]).decode()
    checked_bytes(profile_path, policy["generation_profile_sha256"])
    if (
        (policy["embedding_model_id"], policy["embedding_revision"]) != (MODEL_ID, REVISION)
        or (policy["retrieval_limit"], policy["branch_limit"], policy["rrf_k"]) != (RESULT_LIMIT, BRANCH_LIMIT, RRF_K)
        or not 0 <= policy["similarity_threshold"] <= 1
    ):
        raise ValueError("Frozen retrieval settings differ")

    model_profiles = json.loads((root / "models/generation-gateway.json").read_bytes())
    if set(model_profiles) != set(MODEL_ALIASES):
        raise ValueError("Unexpected generation profiles")
    url = env["GATEWAY_URL"]
    if url not in {GATEWAY_ORIGIN, FIXTURE_ORIGIN}:
        raise ValueError("Gateway must use the authorized HTTPS endpoint or isolated fixture")
    database_password = credential(env, "POSTGRES_PASSWORD_FILE")
    evaluator_passwords = {
        version: credential(env, "POSTGRES_EVAL_" + version.upper() + "_PASSWORD_FILE")
        for version in ("v0", "v1")
    }
    gateway_bearer = credential(env, "GATEWAY_TOKEN_FILE")
    if url == GATEWAY_ORIGIN:
        access = (credential(env, "ACCESS_ID_FILE"), credential(env, "ACCESS_SECRET_FILE"))
    else:
        access = None
    gateway = GatewayClient(url, gateway_bearer, model_profiles, access=access)
    source = CkanClient(json.loads(checked_bytes(Path(env["CDKE_CATALOG_FILE"]), CATALOG_SHA256)))
    budget = PromptBudget(load_token_counters(Path(env["CDKE_TOKENIZER_ROOT"]), profile_path))
    e5_url = env.get("E5_URL", "http://cdke-e5:8080")
    embeddings = EmbeddingsClient(e5_url)

    def connect(user="cdke_app", password=database_password):
        remaining = time_left(60)
        budget_ms = max(1, int(remaining * 1000))
        return psycopg.connect(
            host=env.get("POSTGRES_HOST", "cdke-postgres"), dbname=env.get("POSTGRES_DB", "cdke"),
            user=user, password=password, connect_timeout=max(2, min(4, int(remaining))),
            options=f"-c statement_timeout={min(5000, budget_ms)} -c idle_in_transaction_session_timeout={budget_ms}",
        )

    def ready():
        try:
            with connect() as connection:
                connection.execute("SELECT 1")
            health = httpx.get(e5_url.rstrip("/") + "/healthz", timeout=3, trust_env=False)
            return health.status_code == 200 and health.json().get("revision") == REVISION
        except (psycopg.Error, httpx.HTTPError, OSError, ValueError):
            return False

    def gap_count():
        with connect() as connection:
            return connection.execute("SELECT count(*) FROM knowledge_gaps WHERE status='open'").fetchone()[0]

    predict = compose_predict(
        connect, embeddings, source, gateway, budget, instructions, policy["similarity_threshold"],
        connect_evaluator=lambda version: connect("cdke_eval_" + version, evaluator_passwords[version]),
    )
    return create_app(predict, ready=ready, open_gap_count=gap_count, max_inflight=int(env.get("API_MAX_INFLIGHT", "8")))
