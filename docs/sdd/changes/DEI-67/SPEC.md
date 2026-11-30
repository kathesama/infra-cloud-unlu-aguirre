# DEI-67 Scale the API with KEDA

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-67](https://kathesama.atlassian.net/browse/DEI-67) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Verify the API scales independently through its in-flight request metric.

Outside this story: The fixed 3-by-4 capacity matrix and inference scaling.

Dependencies: DEI-12 metric and Prometheus source, DEI-64 deployed app.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Wire KEDA to the versioned Prometheus in-flight metric. Validate the selector, threshold, min/max replicas and stabilization in rendered configuration. Keep the on-premise capacity profile fixed. | automated_test | [DEI-67](https://kathesama.atlassian.net/browse/DEI-67) |
| AC-02 | Raise controlled in-flight load above threshold and observe API replica growth. Remove load and observe a return to the configured minimum after stabilization. Correlate metric and events with timestamps. | runtime_check | [DEI-67](https://kathesama.atlassian.net/browse/DEI-67) |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Invalid metric target | The rendered wiring check fails. | AC-01 |
| Brief load burst | Interpret replicas with the configured stabilization interval. | AC-02 |
| Load withdrawn | Replicas return to the configured minimum. | AC-02 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-67](https://kathesama.atlassian.net/browse/DEI-67) | In scope | All applicable ACs above. |
| [DEI-45](https://kathesama.atlassian.net/browse/DEI-45) | In scope | AC-01, AC-02 |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-67.
