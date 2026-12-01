"""Citation checks against exact retrieved records and corpus versions."""

from __future__ import annotations

import re


class CitationError(ValueError):
    """An answer cites evidence that was not supplied by retrieval."""


def verify_citations(answer, citations, candidates, *, corpus_version):
    if not re.fullmatch(r"v[01](?:-gap-[0-9a-f]{12})?", corpus_version) or not isinstance(answer, str):
        raise CitationError("Invalid citation context")
    by_id = {row["id"]: row for row in candidates}
    if len(by_id) != len(candidates) or not citations:
        raise CitationError("No unique retrieved evidence to cite")
    seen = set()
    required = ("id", "source_id", "source_url", "source_hash", "corpus_version")
    for citation in citations:
        record_id = citation.get("id")
        marker = citation.get("marker")
        row = by_id.get(record_id)
        if (row is None or not isinstance(marker, str) or not re.fullmatch(r"\[[1-9][0-9]*\]", marker)
                or marker in seen or marker not in answer or row["corpus_version"] != corpus_version
                or any(citation.get(key) != row[key] for key in required)):
            raise CitationError("Citation does not match retrieved evidence")
        quote = citation.get("quote")
        if not isinstance(quote, str) or not quote.strip() or quote not in row["content"]:
            raise CitationError("Citation quote is absent from retrieved evidence")
        seen.add(marker)
    if set(re.findall(r"\[[1-9][0-9]*\]", answer)) != seen:
        raise CitationError("Answer contains an unverified citation marker")
    return citations
