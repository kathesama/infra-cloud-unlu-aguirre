# DEI-7 Construct CKAN corpus versions and enrichment

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-7](https://kathesama.atlassian.net/browse/DEI-7) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Build reproducible CKAN metadata inputs and the bounded enrichment writer for CDKE.

Outside this story: Downloading linked datasets, final-query enrichment, producing embeddings or selecting answers.

Dependencies: DEI-71 archive, DEI-65 persistence and DEI-36 development identity.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Document the approved public Datos Argentina CKAN inventory and preserve canonical record ID, URL, source time, retrieval time, license and content hash with the snapshot. Scope collection to catalog metadata and document allowlisted sources and reader bounds. | review_check | [DEI-7](https://kathesama.atlassian.net/browse/DEI-7) |
| AC-02 | Port the read-only CKAN client, normalization, fragmenting and deduplication. Deterministically materialize immutable v0 and development-derived v1 snapshots and manifests. Replaying the same version never duplicates records or overwrites a different snapshot. | automated_test | [DEI-7](https://kathesama.atlassian.net/browse/DEI-7) |
| AC-03 | Persist gap records and controlled enrichment results with lineage. Distinguish authoritative no-result, fetch failure and replayed requests. Keep writes limited to the allowed workflow and exclude the final set from construction. Expose the materializer to the DEI-66 indexing job. | automated_test | [DEI-7](https://kathesama.atlassian.net/browse/DEI-7) |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Ambiguous license | Exclude the record from admissible input. | AC-01 |
| Duplicate records or content | The manifest remains stable on replay. | AC-02 |
| CKAN timeout or final-mode input | Preserve the classified result and prevent frozen corpus mutation. | AC-03 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-7](https://kathesama.atlassian.net/browse/DEI-7) | In scope | All applicable ACs above. |
| [DEI-31](https://kathesama.atlassian.net/browse/DEI-31) | In scope | AC-01 |
| [DEI-32](https://kathesama.atlassian.net/browse/DEI-32) | In scope | AC-02, with real GKE indexing in DEI-66 |
| [DEI-33](https://kathesama.atlassian.net/browse/DEI-33) | In scope | AC-03, with reevaluation in DEI-6 |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-7.
