"""Run DEI-8 calibration on the sealed development split and print aggregate evidence."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

import psycopg

SERVICE = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    sys.path.insert(0, str(SERVICE / "src"))
    from cdke.embeddings.client import EmbeddingsClient
    from cdke.embeddings.profile import MODEL_ID, REVISION
    from cdke.retrieval.budget import CONTEXT_TOKENS, OUTPUT_TOKENS, PromptBudget, load_token_counters
    from cdke.retrieval.calibration import CORPORA, DEVELOPMENT_SHA256, collect, load_development, select_threshold
    from cdke.retrieval.hybrid import BRANCH_LIMIT, RESULT_LIMIT, RRF_K, PostgresHybridRetriever
    from cdke.retrieval.sufficiency import decide_sufficiency

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--development", type=Path, required=True)
    parser.add_argument("--model-root", type=Path, required=True)
    parser.add_argument("--e5-url", required=True)
    args = parser.parse_args()
    development = load_development(args.development)
    manifests = {
        version: json.loads((SERVICE / "corpus" / "manifests" / f"{version}.json").read_bytes())
        for version in CORPORA
    }
    embeddings = EmbeddingsClient(args.e5_url)
    try:
        with psycopg.connect(connect_timeout=8) as conn:
            conn.read_only = True
            counts = conn.execute(
                "SELECT corpus_version,count(*),count(embedding),count(lexical) "
                "FROM corpus_records WHERE corpus_version=ANY(%s) "
                "GROUP BY corpus_version ORDER BY corpus_version",
                (list(CORPORA),),
            ).fetchall()
            expected_counts = [(v,) + (manifests[v]["record_count"],) * 3 for v in CORPORA]
            if counts != expected_counts:
                raise ValueError("PostgreSQL corpus versions differ from the approved sizes")
            readonly = conn.execute("SHOW transaction_read_only").fetchone() == ("on",)
            if not readonly:
                raise RuntimeError("Calibration requires a read-only PostgreSQL transaction")
            retriever = PostgresHybridRetriever(conn, embeddings)
            controls = {}
            for version in CORPORA:
                rows = retriever.search("Dataset", corpus_version=version)
                signals = {
                    "vector": sum(row["vector_rank"] is not None for row in rows),
                    "lexical": sum(row["text_rank"] is not None for row in rows),
                }
                if not rows or not all(signals.values()) or any(row["corpus_version"] != version for row in rows):
                    raise RuntimeError("Live database did not return the expected version and both retrieval signals")
                if rows != retriever.search("Dataset", corpus_version=version):
                    raise RuntimeError("Live RRF ranking was not repeatable")
                controls[version] = signals
            rankings = collect(retriever, development)
    finally:
        embeddings.close()

    threshold, summaries = select_threshold(development, rankings)
    tokenizer_path = SERVICE / "models" / "generation-tokenizers.json"
    counters = load_token_counters(args.model_root, tokenizer_path)
    budget = PromptBudget(counters)
    prompt_path = SERVICE / "prompts" / "answer-v1.txt"
    instructions = prompt_path.read_text(encoding="utf-8")
    per_model = {alias: {"max_input_tokens": 0, "cited_cases": 0} for alias in counters}
    version_counts = dict.fromkeys(CORPORA, 0)
    for version in CORPORA:
        for row, candidates in zip(development, rankings[version], strict=True):
            decision = decide_sufficiency(row["question"], candidates, corpus_version=version, threshold=threshold)
            if decision["status"] != "sufficient":
                continue
            selected = next(candidate for candidate in candidates if candidate["id"] == decision["record_id"])
            prepared = budget.prepare(instructions, row["question"], selected)
            version_counts[version] += 1
            for alias, count in prepared.input_tokens.items():
                score = per_model[alias]
                score["max_input_tokens"] = max(score["max_input_tokens"], count)
                score["cited_cases"] += 1
    if version_counts != {v: summaries[v]["correct_acceptances"] for v in CORPORA}:
        raise RuntimeError("Prompt fits do not match calibrated accepted evidence")

    print(json.dumps({
        "schema_version": 1, "development_sha256": DEVELOPMENT_SHA256,
        "positive_count": 16, "negative_count": 8,
        "embedding_model_id": MODEL_ID, "embedding_revision": REVISION,
        "decision": "exact_title_structured_ckan_field_and_cosine",
        "selection": "max_correct_acceptances_zero_false_acceptances_then_highest_threshold",
        "similarity_threshold": threshold, "threshold_step": 0.001,
        "retrieval_limit": RESULT_LIMIT, "branch_limit": BRANCH_LIMIT, "rrf_k": RRF_K,
        "lexical_language": "spanish",
        "corpora": {version: manifests[version]["index_sha256"] for version in CORPORA},
        "read_only": readonly, "live_controls": controls, "development": summaries,
        "prompt_sha256": digest(prompt_path), "generation_profile_sha256": digest(tokenizer_path),
        "prompt_budget": {
            "context_tokens": CONTEXT_TOKENS, "output_reserve": OUTPUT_TOKENS,
            "selected_by_corpus": version_counts, "models": per_model,
        },
    }, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
