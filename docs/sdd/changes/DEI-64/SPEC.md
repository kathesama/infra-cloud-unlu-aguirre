# DEI-64 Deploy and verify the hybrid flow

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-64](https://kathesama.atlassian.net/browse/DEI-64) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Deploy CDKE to the authorized GKE platform and verify the genuine hybrid flow.

Outside this story: Repeating the already completed DEI-63 synthetic spike as a release gate or exposing an inbound GPU port.

Dependencies: DEI-68 identities and approval, DEI-65 through DEI-8, DEI-6, DEI-69 CI and k3s evidence, DEI-62 and DEI-63.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | After the k3s gate, run the authorized GitHub Actions deployment with Terraform, Helm and the DEI-68 OIDC identity for the versioned FastAPI image, Service and approved entry, run the ingestion and model-index jobs, and verify workload readiness. Keep E5 and PostgreSQL internal to the cluster. Preserve the course examples at their existing entry points. If an observed GitHub account billing restriction prevents the authorized workflow from starting, accept equivalent local Terraform and Helm execution only under a separately authorized provider plan and record the ADR exception. | runtime_check | [DEI-64](https://kathesama.atlassian.net/browse/DEI-64) |
| AC-02 | Use the real generation gateway on the RTX 5090 over HTTPS Cloudflare Tunnel and Access. Verify inference and monitoring authorization, rotated credential rejection with DEI-68, and no direct origin exposure. Using the pinned Bruno handoff, measure the actual consumer deadline and margin under accepted queue and failure cases. | runtime_check | [DEI-64](https://kathesama.atlassian.net/browse/DEI-64) |
| AC-03 | From GKE with development inputs, demonstrate an indexed answer with a traceable citation, a gap resolved after exactly one enrichment/reindex and reevaluation, and a still-unanswerable query that abstains. Record sanitized request IDs, source identities and outcomes. | runtime_check | [DEI-64](https://kathesama.atlassian.net/browse/DEI-64) |
| AC-04 | Interrupt and restore generation during a controlled development request. Verify typed infrastructure unavailability and circuit-breaker recovery without a gap, then demonstrate a query after app rollout and rollback. | runtime_check | [DEI-64](https://kathesama.atlassian.net/browse/DEI-64) |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Readiness without healthy generation | Retain separate status signals and require the generation smoke. | AC-01 |
| Stale or cross-scope Access credentials | Reject them at the appropriate layer. | AC-02 |
| Connector interruption | Record unavailability and prove recovery without a new gap. | AC-04 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-64](https://kathesama.atlassian.net/browse/DEI-64) | In scope | All applicable ACs above. |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-64.
