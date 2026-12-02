# DEI-71 Prepare the traceable RAG port to UNLu

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-71](https://kathesama.atlassian.net/browse/DEI-71) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Produce the migration map from the pinned local prototype before UNLu ports the application. Protect the sealed evaluation inputs and record historical evidence as historical.

Outside this story: Porting behavior, transferring final questions, and provisioning resources.

Dependencies: DEI-56 extraction inventory, DEI-62, DEI-63 and DEI-36.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Verify the archive tree `f9403c44176436d127f6b4afdb08d3036e380c19` and record source path, immutable identity, UNLu destination, owning story and port/adapt/retain decision for CKAN, data manifests, migrations, E5, RRF, orchestration, gateway client, prompt and evaluation with tests. | review_check | [DEI-71](https://kathesama.atlassian.net/browse/DEI-71) |
| AC-02 | Review candidate inputs for credentials, raw prompts, local paths and private logs. Record the original and sanitized identities where applicable, retain historical data and claims with provenance, and keep source volume and gateway package in place. | review_check | [DEI-71](https://kathesama.atlassian.net/browse/DEI-71) |
| AC-03 | Identify the DEI-36 development input and seal references by digest. Record restricted read access for the final input and a hash-only check usable before execution. Preserve the development/final split and never copy final questions into the branch. | review_check | [DEI-71](https://kathesama.atlassian.net/browse/DEI-71) |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Missing source blob | Hold the specific artifact until its digest is verified. | AC-01 |
| Private artifact | Keep it restricted and document the supported sanitized reference. | AC-02 |
| Final set access requested during port | Use the seal manifest and restricted custody path only. | AC-03 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-71](https://kathesama.atlassian.net/browse/DEI-71) | In scope | All applicable ACs above. |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-71.
