# DEI-66 GKE E5 and corpus index evidence

Codex applied the E5 candidate from signed local commit 3127bbc to the existing authorized GKE Standard workload. The existing private registry supplied the image by digest sha256:52a25a936c83cdd78e15757f43997a22da8e41a35ce3ea137698cef9a3a60208. Exactly two fixed nodes remained in service. The Deployment has one Ready CPU replica and a ClusterIP Service. Its process verified the six pinned files for intfloat/multilingual-e5-small, revision 614241f622f53c4eeff9890bdc4f31cfecc418b3. The isolated image smoke verified the effective torch 2.10.0+cpu runtime against the same candidate.

| Criterion | Observed result |
|---|---|
| DEI-66 AC-01 | The profile passed all eight focused tests. The protected CPU image passed the offline runtime probe. The GKE Deployment became Ready with the exact registry digest and the internal service contract. |
| DEI-66 AC-02 | Both Jobs verified the sealed JSONL hashes and committed to the unchanged PostgreSQL pod and PVC. Independent SQL read-back found the exact vector and lexical row counts. E5 embedded the development queries and an independent SQL cosine lookup using a stored vector returned three neighbors while generation was unavailable. The prior generation spike connector had been deliberately withdrawn. A DNS lookup from the E5 pod confirmed the retired hostname was absent. The actual GKE-to-GPU recovery scenario belongs to DEI-64. |
| DEI-66 AC-03 | Took two 24-query samples with the exact sealed development file, three synthetic warmups, one request in flight and service-local HTTP. Read back the final CPU and memory requests and limits. The workload excluded network time from outside the pod. |

| Corpus | Rows | 384-dimensional vectors | Lexical rows | Approved JSONL SHA-256 |
|---|---:|---:|---:|---|
| v0 | 667 | 667 | 667 | 462a1b9ceddaf16b4b39feef7aad97b77db99bb6fa8fdf4846feff9bd68d79a7 |
| v1 | 2,659 | 2,659 | 2,659 | 254e47a1138cf49dcf1ced202a45856f329c5b318aa8df6ed83bae52469b584e |

| Sample | p50 ms | p95 ms | Max ms | Service peak RSS MiB | Container memory peak MiB |
|---|---:|---:|---:|---:|---:|
| After both full indexing Jobs, request 1 GiB | 31.15 | 40.28 | 43.22 | 1,147.42 | 862.23 |
| After E5 sizing rollout, request 1,280 MiB | 32.62 | 45.73 | 60.22 | 735.45 | 588.04 |

The first sample includes the service memory high-water mark from corpus indexing. The second process had only served the development measurement. Service RSS includes shared and mapped memory and the cgroup value is the container memory accounting. The chosen 1,280 MiB reservation covers the observed service maximum with approximately 12 percent margin. The memory limit remains 2 GiB. CPU request and limit remain 500m and 2. After this adjustment, the Deployment was Ready and PostgreSQL independently reported both versioned vector counts with the same pod and PVC.

The first Helm connection failed before rollout. The retry reused the confirmed image digest and the same authenticated DNS endpoint. The index run finished at 2026-12-01 19:37:41 UTC and the sizing recheck finished at 2026-12-01 19:39:28 UTC. Both temporary Jobs, their payload Secrets and transient local inputs were removed. The internal E5 service, registry image, PostgreSQL and verified vectors remain available to the train.

Original visual evidence was captured at 19:36:11 UTC while both Jobs were present. It shows the actual Deployment, both completed Jobs and the first measurement. The original is retained outside the public repository as dei66-gke-e5-indexes-original.jpg, 71,102 bytes, SHA-256 68b441ae07a6f7ff3dd512a07ec1a24818690133df9df89b4a13c469d78073ed.
