# DEI-66 local E5 and indexing verification

| Criterion | Local observation |
|---|---|
| AC-01 | The focused archive run failed four expected cases on unpinned identity and preapplied prefixes at 2026-12-01T19:06:49Z. The same test file passed all eight at 2026-12-01T19:07:51Z. Its SHA-256 was c9e6601bd2a522f4741a3595b174256d8186584a5b94ff2497d51b71d8d0e1d5. Helm lint and the E5 Deployment, internal Service and index Job render passed. |
| AC-02 | The real pinned E5 model served loopback HTTP. Disposable PostgreSQL with pgvector committed 667 v0 and 2,659 v1 vectors and lexical projections. Replaying v0 preserved both version counts. A tampered manifest was rejected. Cosine lookup succeeded with generation absent. The rehearsal used the existing DEI-7 projections and removed the disposable PostgreSQL. |
| AC-03 | An offline Linux CPU image smoke reported 723 MiB of peak RSS on a synthetic request. This local number provides initial sizing context. The sealed development workload measurement remains the GKE check. |

The first locked-down image run encountered a PyTorch startup dependency on a named operating-system account. The rebuild added that account at the existing unprivileged UID. Under the same read-only filesystem, dropped capabilities, two-CPU limit and 2 GiB limit, the network-disabled smoke passed with torch 2.10.0+cpu and a pinned 384-dimensional unit vector. The vetted linux/amd64 local OCI image ID is sha256:52a25a936c83cdd78e15757f43997a22da8e41a35ce3ea137698cef9a3a60208. The filesystem data contains the public pinned E5 model assets and source, with the corpus projections supplied separately at runtime.
