# DEI-12 Instrument observability and alerts

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-12](https://kathesama.atlassian.net/browse/DEI-12) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Instrument the cloud RAG path with Prometheus metrics, Alloy-to-Loki structured logs and Grafana correlation. Monitor generation availability through the separate monitoring identity.

Outside this story: Changing the inference capacity or performing the fixed load matrix.

Dependencies: DEI-64 real link and DEI-68 identities.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Correlate API, retrieval, gateway and response/abstention by request ID. Export latency, errors, requests in progress, abstention, open gaps and backend state. Disallow prompts, bodies and credentials in structured output. Keep request IDs as log fields and avoid them in Prometheus and Loki index labels. | automated_test | [DEI-12](https://kathesama.atlassian.net/browse/DEI-12) |
| AC-02 | Deploy dashboards and prove Prometheus in GKE scrapes the protected real gateway with its monitoring identity. Check health/readiness and correlate transport failures without disclosing credential values. | runtime_check | [DEI-12](https://kathesama.atlassian.net/browse/DEI-12) |
| AC-03 | Exercise alert firing and recovery for gateway unavailability, excessive abstention and open gaps using controlled development traffic. Record thresholds, windows, alert state and recovery with sanitized evidence. | runtime_check | [DEI-12](https://kathesama.atlassian.net/browse/DEI-12) |
| AC-04 | Collect structured application logs with Alloy and send them to Loki. Reuse the repository's Alloy and Loki baselines. Provision a Grafana view where a development request ID finds that request's ordered log events and duration and links to the associated Prometheus panels for its service, outcome and time window. Verify the linkage from Grafana. Logs contain no prompts, bodies or credentials, and per-request IDs remain out of indexed labels. | runtime_check | [DEI-12](https://kathesama.atlassian.net/browse/DEI-12) and approved course proposal. |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Sensitive content in a request | Logs and metric labels omit the content. | AC-01 |
| Gateway monitoring credential expires | Scrape failure is observable under the monitoring identity. | AC-02 |
| Alert condition clears | Record the resolved transition. | AC-03 |
| Development request ID is selected in Grafana | Show that request's Loki events and link to the corresponding Prometheus window. | AC-04 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-12](https://kathesama.atlassian.net/browse/DEI-12) | In scope | All applicable ACs above. |
| [DEI-47](https://kathesama.atlassian.net/browse/DEI-47) | In scope | AC-01, AC-02, AC-04 |
| [DEI-48](https://kathesama.atlassian.net/browse/DEI-48) | In scope | AC-03 |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-12.
