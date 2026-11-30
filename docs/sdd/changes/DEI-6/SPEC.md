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
| AC-04 | Apply a bounded total consumer deadline and circuit breaker. Classify transport/runtime outages and edge timeouts as typed infrastructure unavailability without registering a gap or returning a partial answer. Preserve distinct capacity and context errors. Disable fallback in final evaluation. | automated_test | [DEI-6](https://kathesama.atlassian.net/browse/DEI-6) |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Unknown citation | Use the approved validation outcome and preserve source traceability. | AC-02 |
| Authorized lookup finds no usable record | Abstain after the single allowed attempt. | AC-03 |
| Gateway timeout or open breaker | Return typed unavailability without a knowledge gap. | AC-04 |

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
