# DEI-67 API autoscaling evidence

| Criterion | Observed result |
|---|---|
| DEI-67 AC-01 | The focused Helm test first failed because the enabled render lacked a ScaledObject. The unchanged assertions then passed for the Deployment selector, Prometheus query, threshold, bounds and stabilization. The disabled render retained fixed replicas. Helm lint and all 32 CDKE regression tests passed. |
| DEI-67 AC-02 | The live HPA moved the API from one to three ready replicas under the development probe and returned it to one ready replica after withdrawal. Prometheus supplied the external value. Both on-premises containers retained their image, start time and profile throughout. |

KEDA chart 2.21.0 was installed in the existing private Kubernetes 1.36
cluster with watchNamespace set to cdke. No other external metrics provider
was present. The new aggregated API became Available and the Helm-owned
ScaledObject selected only Deployment/cdke-api. The configured target was
two requests per API replica, with one to three replicas and 60 seconds of
scale-down stabilization.

| Event | UTC | Observed behavior |
|---|---|---|
| Baseline | 00:30:07 on 2 December 2026 | One ready, one desired, external metric zero |
| Expansion | 00:30:21 and 00:31:37 | HPA successfully requested two and then three replicas on the external metric |
| Load finished | 00:31:52 | The four development workers stopped; 120 responses had the expected citation |
| Contraction | 00:32:37 and 00:33:07 | HPA successfully requested two and then one replica |
| Deployment read-back | 00:33:14 | One ready and one desired with external metric zero |

The sampled Prometheus sum peaked at six. The probe continuously offered
at most four requests. Scrapes across replicas occur at different times,
so the sum can combine requests observed at different instants. The
experiment establishes that the metric crossed the configured threshold and
caused HPA scale-out and scale-in. The fixed-concurrency capacity matrix
uses separate measurements in DEI-14.

The development question identity was verified. The probe sent through the
private API Service with frozen-mode writes disabled and retained only
aggregate outcomes, Prometheus points and Kubernetes events in operator
custody. The final evaluation split stayed sealed.
