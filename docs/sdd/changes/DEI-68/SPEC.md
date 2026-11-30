# DEI-68 Establish secure GKE and link identities

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-68](https://kathesama.atlassian.net/browse/DEI-68) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Prepare the isolated CDKE platform, its private versioned artifact bucket and its minimum-permission deployment and workload identities.

Outside this story: Application deployment and proof against the real GPU gateway, owned by DEI-64.

Dependencies: DEI-71. Cloud actions require explicit resource and cost approval.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Before provisioning, present the selected GCP project, region and zone, reuse or isolated Terraform plan, workload sizing through the 3-replica peak, allowed egress and provider resources, estimated costs and duration including Cloud Storage object versions, retained generations, operations, retrieval or egress where applicable, and the planned retention, and rollback and cleanup ownership. Preserve course environment settings and shared resources. | review_check | [DEI-68](https://kathesama.atlassian.net/browse/DEI-68) and DEI-64. Proposed placement of the platform and cost preflight for approval. |
| AC-02 | Establish the approved GKE baseline and demonstrate permitted outbound HTTPS to the intended Cloudflare path and permission-scoped access to Secret Manager using separate FastAPI and Prometheus workload identities. Deny cross-identity and unauthorized reads. For GitHub Actions deployment reuse the existing `workload_identity_provider` OIDC configuration and deploy service-account binding. Constrain impersonation to the authorized repository, workflow and ref or environment. Grant only the approved CDKE scope and use no static key. | runtime_check | [DEI-68](https://kathesama.atlassian.net/browse/DEI-68) |
| AC-03 | Separate inference and monitoring Access credentials, the gateway bearer, connector identity and model-download credential. Exercise replacement and revoked-credential denial for the authorized Access path using the DEI-63 method, before exposing the real generation path. Keep values out of source, images and logs. | runtime_check | [DEI-68](https://kathesama.atlassian.net/browse/DEI-68) |
| AC-04 | Provide a private Terraform-managed Cloud Storage bucket for versioned configuration and evaluation artifacts. Enable Object Versioning, uniform bucket-level IAM and public access prevention. Give the dedicated GKE evaluation writer only object creation through Workload Identity. Give verified read access to a separate authorized identity. Confirm the writer cannot read, overwrite or delete prior objects, and ordinary app and monitoring identities cannot upload. Document approved retention and cost; keep secrets and sealed queries outside the bucket. | runtime_check | [DEI-68](https://kathesama.atlassian.net/browse/DEI-68) and approved course proposal. |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Budget approval missing | Keep cloud changes at local review. | AC-01 |
| Prometheus asks for inference credentials | The secret read is denied. | AC-02 |
| Prior Access token after rotation | The retired identity is rejected. | AC-03 |
| Evaluation writer reuses an object key | The prior artifact remains intact and the write is rejected. | AC-04 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-68](https://kathesama.atlassian.net/browse/DEI-68) | In scope | All applicable ACs above. |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-68.
