# DEI-70 Deliver the final TP report

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-70](https://kathesama.atlassian.net/browse/DEI-70) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Deliver the final reproducible report for the infrastructure TP and the CDKE evaluation.

Outside this story: Reporting unobserved scenarios or exposing sealed questions and credentials.

Dependencies: DEI-71, DEI-62/63 handoff, DEI-64 RAG proofs, DEI-65/66, DEI-12/67, DEI-14 and DEI-9.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Document the hybrid ADR, provenance of the Datos Argentina metadata, reproducible corpus and retrieval pipeline, evidence selection, citations and the four traceable cases: the three RAG cases from DEI-64 AC-03 (indexed answer with citation, enrichment with one reevaluation and abstention), and the generation outage and recovery case from DEI-64 AC-04. Separate archived local results, the stub spike and verified hybrid outcomes. | review_check | [DEI-70](https://kathesama.atlassian.net/browse/DEI-70) |
| AC-02 | Report authenticated transport, E5 CPU/RAM/latency, PostgreSQL backup/restore, KEDA, Prometheus/Alloy/Loki/Grafana correlation, alert drill, k3s validation, Actions/OIDC disposition, load cells and GKE environment/resources. Include the versioned Cloud Storage bucket, measured or evidenced costs for retained object versions and operations, and any unobserved cost limits. Document restoration and teardown outcomes for temporary project-owned resources. | review_check | [DEI-70](https://kathesama.atlassian.net/browse/DEI-70) |
| AC-03 | Include the frozen protocol, 2-by-2 outputs, metadata and archive object generations/checksums from DEI-9 AC-05, independent judge agreement and limits, including agent scoring and any quantization-method confound. Document an incomplete matrix without a primary ranking if any required cell is invalid. Preserve restricted final data and report with sanitized development examples. | review_check | [DEI-70](https://kathesama.atlassian.net/browse/DEI-70) |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Only a stub result exists | Identify it as synthetic evidence. | AC-01 |
| Cloud cost evidence unavailable | Report the evidentiary limit and the resources actually observed. | AC-02 |
| Incomplete evaluation matrix | Document the limitation without a primary ranking. | AC-03 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-70](https://kathesama.atlassian.net/browse/DEI-70) | In scope | All applicable ACs above. |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-70.
