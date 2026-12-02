"""Read-only DEI-9 cell runner for the deployed GKE API."""
from __future__ import annotations

import hashlib
import json
import os
import time
from pathlib import Path
from uuid import uuid4

import httpx
import psycopg

from cdke.api import server
from cdke.gateway.client import GatewayUnavailable
from cdke.retrieval.hybrid import RetrievalUnavailable
from cdke.retrieval.budget import PromptBudgetExceeded
from cdke.retrieval.sufficiency import decide_sufficiency
from sealed_inputs import verify_projection


def encode(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def identity(connection, corpus):
    records = connection.execute(
        "SELECT id, source_hash, content_hash, embedding::text FROM corpus_records "
        "WHERE corpus_version=%s ORDER BY id", (corpus,),
    ).fetchall()
    if len(records) != {"v0": 667, "v1": 2659}[corpus] or any(row[-1] is None for row in records):
        raise ValueError("Frozen deployed index is incomplete")
    return {"count": len(records), "probe_sha256": hashlib.sha256(encode(records)).hexdigest()}


def counts(connection):
    return list(connection.execute("SELECT (SELECT count(*) FROM knowledge_gaps), "
                                   "(SELECT count(*) FROM request_events)").fetchone())


def gateway_info(client, env, model, profile):
    url = env["GATEWAY_URL"]
    if url != "https://cdke-api.kathesama.ar":
        raise ValueError("Unapproved generation origin")
    headers = {
        "Authorization": "Bearer " + server.credential(env, "GATEWAY_TOKEN_FILE"),
        "CF-Access-Client-Id": server.credential(env, "ACCESS_ID_FILE"),
        "CF-Access-Client-Secret": server.credential(env, "ACCESS_SECRET_FILE"),
    }
    reply = client.get(url + "/v1/models", headers=headers, timeout=15)
    reply.raise_for_status()
    try:
        items = reply.json()["data"]
        entry, = items
        identity = entry["cdke"]
        if (entry["id"] != model or not reply.headers.get("cf-ray")
                or not isinstance(identity, dict)
                or any(identity.get(key) != value for key, value in profile.items())):
            raise ValueError("Observed gateway model differs from the frozen profile")
    except (ValueError, TypeError, KeyError) as exc:
        raise GatewayUnavailable("Unverified generation identity") from exc
    return identity


def _measure_requests(client, retriever, requests, *, model, corpus, threshold, budget, instructions, rows):
    for item in requests:
        question_id, question = item["id"], item["question"]
        candidates = retriever.search(question, corpus_version=corpus)
        if any(candidate["corpus_version"] != corpus for candidate in candidates):
            raise ValueError("Read outside assigned corpus")
        rank = next((index for index, candidate in enumerate(candidates, 1)
                     if item["answerable"] and candidate["source_id"] == item["source_id"]), None)
        decision = decide_sufficiency(question, candidates, corpus_version=corpus,
                                      threshold=threshold)
        prepared = None
        if decision["status"] != "insufficient_evidence":
            evidence = next(candidate for candidate in candidates if candidate["id"] == decision["record_id"])
            try:
                prepared = budget.prepare(instructions, question, evidence)
            except PromptBudgetExceeded:
                return "essential_prompt_overflow"
        request_id = f"dei9-{uuid4().hex[:18]}"
        started = time.monotonic()
        try:
            response = client.post("http://127.0.0.1:8081/predict", headers={"X-Request-ID": request_id},
                                   json={"question": question, "corpus_version": corpus, "model": model,
                                         "evaluation_mode": True})
        except httpx.TransportError:
            return "infrastructure"
        duration = round(time.monotonic() - started, 6)
        try:
            output = response.json()
        except ValueError:
            return "infrastructure"
        if (not isinstance(output, dict) or response.headers.get("X-Request-ID") != request_id
                or output.get("request_id") != request_id):
            return "infrastructure"
        if response.status_code == 400 and output.get("error", {}).get("code") == "prompt_budget_exceeded":
            return "essential_prompt_overflow"
        if response.status_code != 200 and not (
            response.status_code == 502 and output.get("error", {}).get("type") == "model_output"
        ):
            return "infrastructure"
        if response.status_code == 200 and (output["corpus_version"] != corpus or output["gap_id"]
                                           or output["model"] != model or output["degraded"]):
            raise ValueError("Final response changed assigned corpus, model, gap state or fallback")
        if response.status_code == 200 and output["outcome"] == "answered" and (
            prepared is None or output["citations"][0]["content_hash"] != prepared.citation["content_hash"]
        ):
            raise ValueError("Live response used different evidence from the frozen retrieval")
        rows.append({
            "case": question_id, "rank": rank, "request_id": request_id, "http": response.status_code,
            "duration_seconds": duration, "output": output,
            "evidence_hash": hashlib.sha256(encode(prepared.messages)).hexdigest() if prepared else None,
        })
    return "valid"


def evaluate(requests, *, model, corpus):
    verify_projection(requests)
    if corpus not in ("v0", "v1"):
        raise ValueError("A final cell requires its complete sealed split and assigned corpus")
    env = os.environ
    root = Path(env.get("CDKE_ROOT", "/app"))
    policy = json.loads((root / "evaluation/sufficiency-policy.json").read_bytes())
    profile = json.loads((root / "models/generation-gateway.json").read_bytes())[model]
    tokenizers = root / "models/generation-tokenizers.json"
    server.checked_bytes(tokenizers, policy["generation_profile_sha256"])
    instructions = server.checked_bytes(root / "prompts/answer-v1.txt", policy["prompt_sha256"]).decode()
    budget = server.PromptBudget(server.load_token_counters(Path(env["CDKE_TOKENIZER_ROOT"]), tokenizers))
    embeddings = server.EmbeddingsClient(env.get("E5_URL", "http://cdke-e5:8080"))
    db = {
        "host": env.get("POSTGRES_HOST", "cdke-postgres"), "dbname": env.get("POSTGRES_DB", "cdke"),
        "user": "cdke_eval_" + corpus,
        "password": server.credential(env, "POSTGRES_EVAL_" + corpus.upper() + "_PASSWORD_FILE"),
        "connect_timeout": 4, "options": "-c statement_timeout=10000",
    }
    rows = []
    state = "valid"
    index_before = index_after = None
    effective_model = {}
    state_unchanged = None
    try:
        with psycopg.connect(**db) as db_read, httpx.Client(timeout=65, trust_env=False, follow_redirects=False) as client:
            db_read.read_only = True
            index_before = identity(db_read, corpus)
            storage_before = counts(db_read)
            try:
                effective_model = gateway_info(client, env, model, profile)
            except (GatewayUnavailable, httpx.HTTPError):
                state = "infrastructure"
            else:
                retriever = server.PostgresHybridRetriever(db_read, embeddings)
                state = _measure_requests(
                    client, retriever, requests, model=model, corpus=corpus,
                    threshold=policy["similarity_threshold"], budget=budget, instructions=instructions, rows=rows,
                )
            db_read.commit()
            index_after = identity(db_read, corpus)
            storage_after = counts(db_read)
            if index_before != index_after or storage_before != storage_after:
                raise ValueError("Read-only index or state invariants changed during the cell")

            state_unchanged = True
    except (psycopg.OperationalError, RetrievalUnavailable):
        state = "infrastructure"
    finally:
        embeddings.close()

    return {
        "corpus": corpus, "model": model, "disposition": state, "rows": rows,
        "index_identity": index_after or index_before, "state_unchanged": state_unchanged,
        "effective_gateway": effective_model,
        "fallback": False, "read_only": True,
    }


if __name__ == "__main__":
    raise SystemExit("Use the verified run_cell.py launcher")
