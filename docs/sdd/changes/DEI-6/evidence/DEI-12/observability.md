# DEI-12 observability evidence

All checks used the authorized private GKE deployment and development fixtures.
The co-located monitoring stack consumes existing node capacity and uses
ephemeral storage. The final evaluation split remained sealed.

| Criterion | Observed result |
|---|---|
| DEI-12 AC-01 | Both focused tests first failed at missing structured events and duration metrics. The unchanged assertions and all 30 CDKE tests passed after the change. The offline Docker image smoke passed. |
| DEI-12 AC-02 | The [UNLu OIDC run](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46776530913) rolled out the revised API. From GKE, the Prometheus target API reported both cdke_api and cdke_gateway up with empty last errors. The api backend readiness and the protected gateway runtime availability series were both 1. Prometheus mounted the separate monitoring pair through Workload Identity. |
| DEI-12 AC-03 | All three configured alert rules passed promtool and fired and recovered in GKE under bounded development checks. |
| DEI-12 AC-04 | The deployed Grafana dashboard and configured data sources returned the same development request's Loki event sequence, duration and associated Prometheus outcome series. The Loki label index omitted request IDs. |

## Alert drills

The rules evaluate every 15 seconds with a 30-second firing delay.

- Gateway unavailability began inactive with up=1. A bounded interruption
  of only the dedicated connector produced up=0, pending and firing.
  After restart and scrape recovery it returned to inactive with up=1.
- The abstention rule requires more than 50 percent of completed outcomes
  and at least five completions in a two-minute window. Ten HTTP 200
  abstentions from an authorized development fixture drove it from
  inactive through pending and firing and back to inactive.
- A single synthetic open gap drove the third rule through the same
  states. The fixture row was removed and confirmed by its scoped delete
  result. No existing gap was edited.

## Grafana trace

The real development request dei12-4f16642ba7a3-dashboard returned HTTP 200
and a verified citation. From Grafana's provisioned Loki datasource, the
view returned cdke_request, cdke_retrieval, cdke_gateway and cdke_response in
that order. The response duration was 3.490879 seconds and its outcome was
answered. The dashboard's duration panel links to the Prometheus latency
panel filtered by outcome and retains the selected time window. Querying
that panel's datasource for the same window returned one finite answered
series. Request ID remains a JSON field. The Loki label index check
confirmed it was not indexed and the Prometheus metric uses the finite
outcome categories.

The initial Loki release failed because the chart omitted the writable
path when persistence was disabled. The final version mounts /var/loki
with a bounded emptyDir and preserves the read-only root filesystem. Alloy
and Loki then ingested the verified event stream without observed drop
errors for the authorized entries. The checked result used Helm release
versions Loki 7.3.0, Alloy 1.13.0 and Grafana 10.5.15.
