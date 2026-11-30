# DEI-8 Implement hybrid retrieval

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-8](https://kathesama.atlassian.net/browse/DEI-8) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Implement versioned hybrid retrieval, deterministic evidence selection and explicit sufficiency.

Outside this story: Reranking, an external search engine or LLM-scored sufficiency.

Dependencies: DEI-66 E5/indexes, DEI-65 PostgreSQL, DEI-36 development set.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Use the internal E5 query encoding for vector search and PostgreSQL full-text search for lexical retrieval. Fuse ranks with RRF and produce deterministic version-scoped candidates with source ID, URL, scores and lineage. | automated_test | [DEI-8](https://kathesama.atlassian.net/browse/DEI-8) |
| AC-02 | Use a vector-similarity threshold calibrated only with the 24 development queries (16 answerable, 8 absent). Persist the fixed retrieval and threshold configuration with the development receipt. Distinguish low evidence from a retrieval or E5 failure. | automated_test | [DEI-8](https://kathesama.atlassian.net/browse/DEI-8) |
| AC-03 | Use one deterministic evidence selection and context-fit rule shared by Qwen and Gemma for each corpus/query pair. Preserve source and citation markers for the selected record. A failed essential prompt budget produces a typed technical error with no gap. | automated_test | [DEI-8](https://kathesama.atlassian.net/browse/DEI-8) |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Equal ranks | Use the fixed tie break and record provenance. | AC-01 |
| At the sufficiency boundary | Apply the calibrated threshold rule exactly. | AC-02 |
| Essential input exceeds model context | Return a typed technical error and leave gap state untouched. | AC-03 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-8](https://kathesama.atlassian.net/browse/DEI-8) | In scope | All applicable ACs above. |
| [DEI-34](https://kathesama.atlassian.net/browse/DEI-34) | In scope | AC-01 |
| [DEI-35](https://kathesama.atlassian.net/browse/DEI-35) | In scope | AC-02, AC-03 |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-8.
