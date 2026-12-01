# DEI-65 GKE PostgreSQL evidence

Codex executed the authorized PostgreSQL drill on the existing private-node GKE cluster. Observation window 2026-12-01T18:37:32Z to 2026-12-01T18:41:40Z. The deployed Helm chart and migrations came from local train commit 02bc235. Helm 3.19.0 and kubectl 1.36.1 reached the DNS control plane over validated TLS using the scoped operator identity.

| Criterion | Observed result |
|---|---|
| DEI-65 AC-01 | The primary StatefulSet had one Ready replica. PostgreSQL was reachable through its internal ClusterIP Service from the isolated restore pod. The standard-rwo CSI claim was Bound at 10 GiB. The StatefulSet retains its claim on deletion and scale-down. Its backed disk has the Delete reclaim policy on explicit claim deletion. Both migrations applied and pgvector reported 0.8.7. |
| DEI-65 AC-02 | Recreated only the primary PostgreSQL pod using its observed UID. The replacement became Ready on the same PVC and PV. The source and isolated restore servers had distinct identities and claims. Passing the source as the target failed the guard before restore. A custom-format pg_dump was streamed to private operator storage and successfully streamed into pg_restore. Source before restart, source after restart, restored target and source after restore matched both schema versions, extension version, counts and representative digest. |
| DEI-65 AC-03 | Covered by the recorded local replay and version isolation test. See [local verification](postgres-local.md). |

The synthetic run returned one row each in corpus_records, request_events, evaluation_runs and knowledge_gaps. The representative PostgreSQL digest of those generated rows was a85ad62b43f6a08a6016b8ffbd8ea19b. The custom-format archive SHA-256 was 04990e4e4a733c292c950dd0c6debc676f9323053e5408d8f62c9969e5260809. The source claim derived identity proof before and after pod replacement was 522279552a27a87f.

The restore release, PVC, PV, Google persistent disk and namespace were removed. Kubernetes and Compute Engine read-backs yielded HTTP 404 for the scoped temporary disk resources after teardown. The local dump and transient client credentials were removed. Source read-back confirmed 0,0,0,0 remaining synthetic rows and the same retained Ready primary StatefulSet and PVC. No historical volume was used.

Original visual evidence was captured at 18:40:06 UTC while both StatefulSets were Ready and both PVCs were Bound. The image shows the read-only Kubernetes query and the actual operator receipt values. It is retained outside the public repository as dei65-gke-postgres-restore-original.jpg, 79,934 bytes, SHA-256 3148fe8065d8597e54d4cd869564ed10b3e7a216feadc69675a8fbe67179927b. This public text records the checks and omits the screenshot bytes, Kubernetes endpoint, resource UIDs and operator credentials.
