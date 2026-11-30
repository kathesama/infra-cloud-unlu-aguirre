# DEI-65 Persist CDKE state in PostgreSQL

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-65](https://kathesama.atlassian.net/browse/DEI-65) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Operate PostgreSQL with pgvector as the authoritative CDKE persistence in GKE.

Outside this story: Moving or deleting the historical local database or importing the classroom data volume.

Dependencies: DEI-68 platform and namespace.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Deploy PostgreSQL as a StatefulSet with an internal Service and PVC. Record storage class, capacity and retention. Apply versioned migrations for corpus and indices, gaps, requests and evaluation state, and verify pgvector. | runtime_check | [DEI-65](https://kathesama.atlassian.net/browse/DEI-65) |
| AC-02 | Recreate the database pod and prove fixture rows survive. Back up to the approved destination, restore into an isolated target and verify schema, row counts and representative digests. Prove the restore leaves the source untouched. | runtime_check | [DEI-65](https://kathesama.atlassian.net/browse/DEI-65) |
| AC-03 | Verify a replay-safe migration and rebuild path and a version-aware schema that can reconstruct derived indexes from approved snapshot manifests. The real E5-backed v0/v1 rebuild is owned by DEI-66. | automated_test | [DEI-65](https://kathesama.atlassian.net/browse/DEI-65) |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Pod replacement | The existing PVC preserves state. | AC-02 |
| Restore target aliases source | Reject the restore destination. | AC-02 |
| Repeated migration or index rebuild | Apply replay-safe state transitions with version boundaries. | AC-03 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-65](https://kathesama.atlassian.net/browse/DEI-65) | In scope | All applicable ACs above. |
| [DEI-42](https://kathesama.atlassian.net/browse/DEI-42) | In scope | AC-01, AC-02, AC-03 |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-65.
