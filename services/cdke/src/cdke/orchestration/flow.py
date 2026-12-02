"""The bounded retrieval, enrichment and generation use case."""
from __future__ import annotations

from time import monotonic

from cdke.retrieval.citations import verify_citations
from cdke.retrieval.sufficiency import allowed_versions, decide_sufficiency
from cdke.telemetry import elapsed_since, event


class BackendUnavailable(RuntimeError):
    pass


class SourceLookupUnavailable(BackendUnavailable):
    """Evidence was insufficient and the authorized CKAN lookup failed."""


def run_flow(question, *, corpus_version, model, request_id, retriever, threshold,
             enrich, index_delta, generate, budget, instructions, allow_enrichment=True):
    def retrieve(delta=None):
        phase = "reevaluation" if delta else "base"
        started = monotonic()
        outcome = "failed"
        try:
            rows = retriever.search(question, corpus_version=corpus_version, delta_version=delta)
            decision = decide_sufficiency(question, rows, corpus_version=corpus_version,
                                          threshold=threshold, delta_version=delta)
            outcome = decision["status"]
            return rows, decision
        finally:
            event("cdke_retrieval", request_id, phase=phase, outcome=outcome,
                  duration_seconds=elapsed_since(started))

    result = dict(request_id=request_id, outcome="abstained", answer=None, citations=[],
                  gap_id=None, corpus_version=corpus_version, model=model, degraded=False)
    rows, decision = retrieve()
    if decision["status"] == "insufficient_evidence":
        if not allow_enrichment:
            return result
        gap = enrich(question=question, corpus_version=corpus_version)
        result["gap_id"] = gap.get("gap_id")
        outcome = gap["outcome"]
        if outcome == "source_failure":
            raise SourceLookupUnavailable("Authorized CKAN source is unavailable")
        if outcome in {"abstained", "already_abstained"}:
            return result
        if outcome not in {"resolved", "already_resolved"}:
            raise BackendUnavailable("Unexpected enrichment outcome")
        delta = gap["corpus_version"]
        if len(allowed_versions(corpus_version, delta)) != 2:
            raise BackendUnavailable("Missing authorized delta")
        index_delta(delta)
        rows, decision = retrieve(delta)
        result["corpus_version"] = delta
        if decision["status"] == "insufficient_evidence":
            return result

    evidence = next(row for row in rows if row["id"] == decision["record_id"])
    prepared = budget.prepare(instructions, question, evidence)
    started = monotonic()
    outcome = "failed"
    try:
        answer, generation = generate(model=model, messages=prepared.messages, request_id=request_id)
        outcome = "completed"
    finally:
        event("cdke_gateway", request_id, outcome=outcome, duration_seconds=elapsed_since(started))
    citation = {**prepared.citation, "quote": evidence["content"]}
    verify_citations(answer, [citation], [evidence], corpus_version=evidence["corpus_version"])
    result.update(outcome="answered", answer=answer, citations=[citation], generation=generation)
    return result
