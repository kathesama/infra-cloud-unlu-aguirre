# DEI-9 Run the frozen final evaluation

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-9](https://kathesama.atlassian.net/browse/DEI-9) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Run the definitive blinded, frozen 2-by-2 evaluation from GKE on the real gateway.

Outside this story: Final-input tuning, online augmentation during the comparison or substituting historical/local results.

Dependencies: DEI-36 seal, DEI-7/8/66 frozen corpus and indices, DEI-64 real link, DEI-69 runner, DEI-68 artifact bucket and writer identity, and DEI-71 restricted handoff.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Verify byte-for-byte DEI-36 seal identities for 24 development (16 answerable, 8 absent) and 25 held-out final (20 answerable, 5 absent) queries. Freeze corpus and indices, prompt, retrieval, thresholds, context fit, protocol and rubric on development. During final runs permit only reads of the assigned corpus and prohibit CKAN lookup and enrichment. Compare corpus/index identities before and after. | automated_test | [DEI-9](https://kathesama.atlassian.net/browse/DEI-9) |
| AC-02 | Compute Hit@k and MRR on the 20 answerable finals and separate rubric, citations, abstention, latency and error metrics. Persist per-cell `metadata.json` with prompt/protocol/rubric hashes, E5 revision and digest, model/runtime/driver/quantization identity, application/backend, corpus/index identity, parameters, tokenizers and templates, rule and context limits, judge identities and seed. | automated_test | [DEI-9](https://kathesama.atlassian.net/browse/DEI-9) |
| AC-03 | Pilot two independent agent judges on development. Allow an initial pass and at most two repeats. Freeze protocol only when quadratic-weighted kappa reaches 0.61 or higher, otherwise stop final scoring. Use separate contexts, provider/family/model/version records and models outside Qwen and Gemma, preferring a different provider or family for the second judge. | runtime_check | [DEI-9](https://kathesama.atlassian.net/browse/DEI-9) |
| AC-04 | Run Qwen3 14B-AWQ and Gemma 3 12B sequentially via vLLM with the four frozen GKE cells, both profiles in 4 bits and fallback off. Supply identical evidence to both models for each query/corpus. Mask corpus/model and randomize order by registered seed. Both judges independently score all valid responses. Preserve disagreements and invalidate affected outage runs. A single essential prompt overflow invalidates the cell and leaves the question sealed and outside rubric, abstention and gap counts. Use no primary ranking when any cell remains invalid, and disclose an unreliable rubric ranking if final kappa is below 0.61. | runtime_check | [DEI-9](https://kathesama.atlassian.net/browse/DEI-9) |
| AC-05 | Write each run's approved configuration snapshot, sanitized evaluation results and per-cell `metadata.json` to the private DEI-68 bucket using the dedicated Workload Identity writer, under explicit configuration version and run identifiers. Use append-only object keys with create-only preconditions. Record object generation and checksum, then verify read-back through the separately authorized reader. Exclude secrets, raw request/response bodies, sealed queries and their expected answers. Keep any necessary restricted results outside the artifact bucket. | runtime_check | [DEI-9](https://kathesama.atlassian.net/browse/DEI-9) and approved course proposal. |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Changed set hash | Stop before evaluation and verify custody. | AC-01 |
| Archive has a missing cell artifact or sealed text | Block completion and retain only the sanitized artifact disposition. | AC-05 |
| Judge pilot below 0.61 after three rounds | Stop final scoring and preserve the observed results. | AC-03 |
| Essential prompt overflow on one query | Invalidate the cell, retain the sealed query and omit primary ranking if any cell remains invalid. | AC-04 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-9](https://kathesama.atlassian.net/browse/DEI-9) | In scope | All applicable ACs above. |
| [DEI-36](https://kathesama.atlassian.net/browse/DEI-36) | No implementation impact | Historical seal is an input verified by AC-01. Keep the Jira item Done. |
| [DEI-37](https://kathesama.atlassian.net/browse/DEI-37) | In scope | AC-01, AC-02, AC-04 |
| [DEI-38](https://kathesama.atlassian.net/browse/DEI-38) | In scope | AC-02, AC-04, AC-05 |
| [DEI-39](https://kathesama.atlassian.net/browse/DEI-39) | In scope | AC-03, AC-04 |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-9.
