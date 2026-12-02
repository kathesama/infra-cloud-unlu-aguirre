# DEI-6 Implement the CDKE API and orchestration

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-6](https://kathesama.atlassian.net/browse/DEI-6) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Deliver the dedicated FastAPI API and framework-independent CDKE orchestration in UNLu.

Outside this story: Changing the gateway contract, streaming, or serving generative weights in GKE.

Dependencies: DEI-7 corpus/enrichment, DEI-8 retrieval, DEI-62 contract and DEI-63 transport handoff.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Expose `/predict`, `/healthz` and `/metrics` in an isolated UNLu service. Version OpenAPI for request, response, typed errors, correlation ID and health/readiness. Preserve classroom services and their existing entry points. | automated_test | [DEI-6](https://kathesama.atlassian.net/browse/DEI-6) |
| AC-02 | Recover evidence through the retrieval port, render the versioned prompt with the selected provenance and validate citations against retrieved sources. Call the gateway JSON contract with the active model and preserve request ID, model, revision, digest, runtime and usage internally. | automated_test | [DEI-6](https://kathesama.atlassian.net/browse/DEI-6) |
| AC-03 | On insufficient evidence in development/operational mode, record the gap, invoke the authorized lookup and enrichment, and reevaluate once against the allowed index. Abstain if evidence remains insufficient. Honor read-only frozen evaluation mode. | automated_test | [DEI-6](https://kathesama.atlassian.net/browse/DEI-6) |
| AC-04 | Use a single deadline of at most 60 seconds for an admitted prediction, including synchronous PostgreSQL persistence and acknowledgement. Keep the gateway circuit breaker. Reserve part of the deadline for persistence before starting COMMIT. Classify transport and runtime outages, edge timeouts, and persistence failures with a known aborted outcome as typed infrastructure unavailability. An infrastructure failure does not create a knowledge gap, and an error carries no partial answer. A success that requires persistence is returned only after PostgreSQL confirms COMMIT. If COMMIT may have been submitted and the outcome cannot be established by the deadline or after an acknowledgement failure, return HTTP 503 with error code `persistence_outcome_unknown`, type infrastructure, and the original request ID. Retain that ID in the durable request event for a committed write so operators can reconcile the outcome. Preserve distinct capacity and context errors. Disable fallback in final evaluation and keep evaluation read-only. | automated_test | [DEI-6](https://kathesama.atlassian.net/browse/DEI-6) |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Unknown citation | Use the approved validation outcome and preserve source traceability. | AC-02 |
| Authorized lookup finds no usable record | Abstain after the single allowed attempt. | AC-03 |
| Gateway timeout or open breaker | Return typed unavailability without a knowledge gap caused by the outage. | AC-04 |
| Remaining budget below the persistence reserve, or PostgreSQL confirms rejection | Return typed unavailability and discard the request's provisional writes. | AC-04 |
| COMMIT acknowledgement is unavailable and the outcome is unknown | Return HTTP 503 with `persistence_outcome_unknown` and the original request ID within the deadline. A genuine knowledge gap may be durable if the transaction committed. | AC-04 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-6](https://kathesama.atlassian.net/browse/DEI-6) | In scope | All applicable ACs above. |
| [DEI-27](https://kathesama.atlassian.net/browse/DEI-27) | No implementation impact | Historical local planning approval, preserved as Done. |
| [DEI-28](https://kathesama.atlassian.net/browse/DEI-28) | In scope | AC-01 |
| [DEI-29](https://kathesama.atlassian.net/browse/DEI-29) | In scope | AC-02, AC-03 |
| [DEI-30](https://kathesama.atlassian.net/browse/DEI-30) | In scope | AC-02, AC-03, AC-04 |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-6.
