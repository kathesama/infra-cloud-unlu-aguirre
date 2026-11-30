# DEI-14 Execute the fixed load matrix

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-14](https://kathesama.atlassian.net/browse/DEI-14) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Measure API load at fixed replicas and bounded, unchanged on-premise capacity.

Outside this story: KEDA reaction tests or changing the gateway model and capacity mid-matrix.

Dependencies: DEI-64 real link, DEI-67 control/restore, DEI-69 runnable checks and DEI-59 calibrated gateway profile.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Version the fixed 3-by-4 matrix of 1, 2 and 3 API replicas by 1, 2, 5 and 10 concurrent requests against the same entry. Select development inputs, pin the admission/context profile and record actual replicas per cell. Verify the harness identifies 429 and timeout independently of successful completions. | automated_test | [DEI-14](https://kathesama.atlassian.net/browse/DEI-14) |
| AC-02 | Execute all 12 cells on the real GKE and gateway path. Report successes, successful throughput and latency, 429, timeouts and capacity attribution. Record whether the API, tunnel or GPU queue is saturated. Restore KEDA settings at exit. | runtime_check | [DEI-14](https://kathesama.atlassian.net/browse/DEI-14) |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Observed replicas differ from the cell | Reject the measurement and retain the attempt. | AC-01 |
| GPU queue returns 429 | Count it separately from successful throughput. | AC-02 |
| Execution interrupted | Restore the prior KEDA settings and mark affected cells incomplete. | AC-02 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-14](https://kathesama.atlassian.net/browse/DEI-14) | In scope | All applicable ACs above. |
| [DEI-52](https://kathesama.atlassian.net/browse/DEI-52) | In scope | AC-01 |
| [DEI-53](https://kathesama.atlassian.net/browse/DEI-53) | In scope | AC-02 |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-14.
