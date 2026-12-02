# DEI-66 Run E5 in GKE and rebuild indexes

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-66](https://kathesama.atlassian.net/browse/DEI-66) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Run pinned CPU embeddings inside GKE and rebuild both corpus indices there.

Outside this story: Generation, external E5 serving or reranking.

Dependencies: DEI-7 manifests, DEI-65 PVC and DEI-68 workload identity.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Serve `intfloat/multilingual-e5-small` at revision `614241f622f53c4eeff9890bdc4f31cfecc418b3` through a separate CPU-only internal Deployment. Verify the effective artifact and enforce E5 query/passage prefixes, unit normalization and dimension compatibility. | automated_test | [DEI-66](https://kathesama.atlassian.net/browse/DEI-66) |
| AC-02 | Vectorize and regenerate both v0 and v1 indexes in GKE using their pinned manifests. Record corpus and model identity, counts and index verification, and prove retrieval support remains available while the generation link is interrupted. | runtime_check | [DEI-66](https://kathesama.atlassian.net/browse/DEI-66) |
| AC-03 | Measure CPU embedding latency and RAM with development input and record the sample conditions, model revision and effective requests and limits. Update resource values from the observations. | runtime_check | [DEI-66](https://kathesama.atlassian.net/browse/DEI-66) |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Unexpected prefix or digest | Fail the artifact or request contract check. | AC-01 |
| Generation tunnel unavailable | E5 and indexing remain available. | AC-02 |
| Memory pressure | Record actual measurements and adjust approved sizing before final use. | AC-03 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-66](https://kathesama.atlassian.net/browse/DEI-66) | In scope | All applicable ACs above. |
| [DEI-25](https://kathesama.atlassian.net/browse/DEI-25) | In scope | AC-01, AC-02, AC-03 |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-66.
