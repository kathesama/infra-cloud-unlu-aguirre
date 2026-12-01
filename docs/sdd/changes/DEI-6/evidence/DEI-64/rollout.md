# DEI-64 rollout observations

The authorized scope is the existing CDKE GKE environment, the two candidate private registry images and the real gateway using the separately approved authenticated hostname. The 24-hour GKE approval window and cost recorded in DEI-68 apply. This record retains observations only.

| Criterion | Observed disposition |
|---|---|
| DEI-64 AC-01 | Partial. The chart credential bootstrap rendered correctly for GKE and the k3s fixture remained usable. All 28 local regression tests and hosted candidate CI passed. GitHub started the approved workflow through OIDC. The full Terraform plan returned exit 1 with denied metadata reads in Secret Manager and Cloud Storage. The same candidate Terraform definitions, the approved input and remote state produced exit 0 with no changes under the platform operator. Helm and application readiness are pending. |
| DEI-64 AC-02 | Partial. The pinned local gateway completed one real Qwen3 14B-AWQ request on the RTX 5090 in 32.002 seconds, with the pinned revision and nonzero completion usage. The missing bearer was rejected with 401. The dedicated connector reported healthy, and the gateway, engine and connector had no published local ports. Its route configuration has distinct Access JWT audiences for inference and monitoring and a closed fallback route. The route hostname is unpublished pending app readiness. GKE transport, credential rotation, queue margin and the pinned Bruno replay are pending. |
| DEI-64 AC-03 | Pending. The authorized development fixture was verified against its DEI-36 seal. No final question was accessed. |
| DEI-64 AC-04 | Pending. The local and k3s rehearsals remain supporting evidence. The actual connector interruption, rollback and restored query in GKE must still run. |

On 1 December 2026 the operator observed five enabled Secret Manager versions for the separately authorized identity pairs and gateway bearer. The workload reads only its scoped secrets through the GKE identity and keeps the mounted bootstrap credentials in memory. No credential or evaluation input appears in this receipt. The publication review found previously published files unchanged and verified the only OCI-digest finding as image metadata.

- [Candidate hosted CI](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46754005851)
- [Original OIDC deployment run](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46754192617)
- [Hosted Terraform permission diagnosis](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46756019444)
