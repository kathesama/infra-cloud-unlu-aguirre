# DEI-68 authenticated preflight

Codex observed the GCP inventory and Terraform review on 2026-12-01. Candidate source commit `098ba113a80256ac4d913f12f2bdad1332f44f6e`. This is the pre-approval receipt for DEI-68 AC-01. It records a private candidate plan. The live authorization, apply and runtime AC-02 through AC-04 remain pending.

## Inventory and scope

- Verified the configured UNLu project, billing link, selected `us-central1-a` zone and E2 sizing with authenticated reads. Regional quota observation showed 200 available CPUs, 2,458 GB of disk quota and eight static/in-use address slots. The project had zero GKE clusters at the time of the inventory.
- Verified three proposed, mutually disjoint private ranges against 42 observed primary or secondary project ranges. Exact ranges, project metadata and plan inputs stay in the isolated local profile.
- The `cdke/dev/` remote state prefix was empty before and after the candidate preview. The confirmed GCS state bucket was used for metadata reads only. Reviewed the candidate in a scratch local backend so it could neither write GCS state nor acquire a remote lock.
- Executed Terraform 1.16.5 with the signed Google provider 6.40.0. The candidate used the committed resource configuration and the real project inputs. The sole scratch configuration difference was backend isolation. `terraform plan -detailed-exitcode` exited 2, with 25 creates, zero updates and zero deletes. The binary is a review-only artifact. Generate the final plan against the authorized state backend before any apply and reconcile its action list with this receipt.

| Scope | Planned creates |
|---|---:|
| Dedicated VPC, subnet, router, NAT and one outbound NAT address | 5 |
| Private-node zonal GKE cluster, CPU node pool, node service account and project IAM member | 4 |
| CDKE Artifact Registry and its two scoped IAM members | 3 |
| Five empty credential containers and five scoped Secret Manager IAM members | 10 |
| Private versioned artifact bucket and two bucket IAM members | 3 |
| Total | 25 |

The cost assumption is **USD 15.06 for a 24-hour run before credits**, within a **USD 25 proposed operational envelope**. See the [cost assumptions and teardown scope](../../../../../operations/cdke-cloud-runbook.md). Actual charges depend on resource runtime and usage.

## Prerequisites outside the 25-create receipt

1. **Secret Manager.** Metadata reads returned `SERVICE_DISABLED`. Enable `secretmanager.googleapis.com` in the target project only after separate provider authorization. Validate API availability and check the intended name set again. This activation is project-scoped and was outside the Terraform candidate.
2. **GitHub deployment trust.** Read back the active GitHub issuer and the deploy service account. The workload identity binding selects the repository. The returned bindings and provider condition do not demonstrate restriction to the deployment workflow, branch or environment. The currently listed dev and prod GitHub environments have zero protection rules and no deployment branch policy. The registry publisher is distinct from the deploy service account. [Google Cloud Workload Identity Federation](https://docs.cloud.google.com/iam/docs/workload-identity-federation-with-deployment-pipelines)
3. **Bound the deployer while preserving course behavior.** Prepare a mapping and deployer-specific binding admitting the expected repository identity, `deploy.yml`, and exact permitted ref/environment pairs. Preserve the existing course `main` deployment path for `dev` and `prod`, and define a separately approved CDKE environment and deployment ref. Retain the independent registry publisher binding. Preserve any unrelated provider mappings. Read back the resulting trust and verify both allowed and denied claims before authorizing a deployment. The one observed prior deployment ran on `main` through manual dispatch.

The preview did not apply a plan or change authentication, API enablement, GitHub, IAM, Cloudflare or cloud resources. State inputs, provider identities, addresses, raw JSON, local paths, personal data and credentials are omitted from this receipt.

## Authorized provider readiness changes

Observed 2026-12-01T12:50:48Z. Secret Manager read-back: 12/01/2026 12:44:14. OIDC read-back: 12/01/2026 12:48:41.

- Secret Manager API read back as enabled. All five proposed secret containers returned HTTP 404 on metadata reads after activation. Terraform will create empty containers during the approved application of the plan. Secret values and versions remain a separately controlled runtime input.
- Added and read back one scoped attribute mapping on the existing GitHub workload identity provider. Preserved its pre-existing mappings and attribute condition. Replaced the deployment service account's repository-wide Workload Identity User member with the exact scoped principal. Preserved the independent registry publisher's policy and all unrelated deployer bindings.
- The new predicate requires the verified numeric GitHub repository and owner IDs, manual dispatch and the exact `deploy.yml` workflow at the asserted ref. It admits `dev` and `prod` from `main`, and `cdke-dev` from the approved train branch or `main`. Within the deployment account, alternate refs, workflows and missing environments fail closed. Compiled and evaluated the predicate with CEL Go 0.26.1 on 12 synthetic claims. Four expected contexts passed and eight expected denials passed. The live GitHub token exchange remains pending the appropriate workflow and runtime authorization.
- Re-ran Terraform 1.16.5 against the authenticated project after both changes. The plan still contains the same 25 creates, zero updates and zero deletes, with identical resource addresses and proposed values. The remote `cdke/dev/` prefix remained empty after the review.

The native GCS backend creates an empty remote state when one is absent. Keep this review artifact isolated until approval covers remote state initialization and provisioning. On approval, initialize the named state prefix, generate a fresh native-backend plan and compare its exact actions and proposed values with the reviewed list before any apply. [Terraform GCS backend source](https://raw.githubusercontent.com/hashicorp/terraform/v1.16.5/internal/backend/remote-state/gcs/backend_state.go)

## Authorized GCS initialization and provisioning

Katherine authorized the exact 25-create resource scope and its 24-hour operating window. The approved plan was regenerated with the native GCS backend after initializing the dedicated state prefix. Terraform 1.16.5 and Google provider 6.40.0 produced the same addresses, actions, proposed values and unknown-value structure as the authenticated review. The saved plan was applied with state locking. The first operation created 18 resources and stopped after Google rejected seven IAM grants with HTTP 400 because the GKE Workload Identity pool did not yet exist. After GKE reached RUNNING, a scoped recovery plan matched those seven approved grants. Five previously unknown secret IDs were verified against the corresponding live Secret Manager resources. Applying the recovery plan added exactly those seven grants, and the remote state listed all 25 reviewed addresses.

The apply started at 2026-12-01T12:57:23Z. The two operations created **25 approved resources in total**, with zero updates and zero deletions. The authorized window ends at **2026-12-02T12:57:23Z (09:57:23 Buenos Aires)**. The USD 15.06 figure is the 24-hour estimate before credits. USD 25 is the operating envelope. No automatic shutdown is configured.

### Provider read-back

Verified at 2026-12-01T13:15:04Z.

- The zonal GKE control plane and CPU pool were running in us-central1-a. The control plane uses its IAM-controlled DNS endpoint with IP endpoints disabled. The Kubernetes API reported both workers Ready without external node IPs. Workload Identity Federation was enabled.
- Cloud NAT read-back confirmed one manually allocated egress address. The Docker Artifact Registry and the five Secret Manager containers were present. The credential containers had zero secret versions.
- The evidence bucket read-back confirmed versioning, uniform bucket-level IAM, enforced public access prevention and distinct Workload Identity principals for object creation and reading.
- The five secret policies each listed the single approved accessor. The inference and monitoring identities are separate.
- The live workflow OIDC exchange, pod identity and egress probes, Access rotation rehearsal and bucket fixture permissions await their runtime executions. No application rollout ran as part of the provisioning receipt.

The unrestricted recovery preview also proposed updating the legacy GKE `private_cluster_config.enable_private_endpoint` attribute. The scoped recovery excluded that change. The running cluster verified as DNS-only with IP endpoints disabled. Before relying on another unrestricted apply, reconcile that attribute and record the dependency ordering between the GKE identity pool and workload IAM grants.

### Terraform reconciliation after provisioning

At 2026-12-01T13:45:55Z, the Codex execution operator reproduced the ordering defect locally with Terraform 1.16.5. The dependency graph had no path from either of the two Workload Identity IAM resource declarations to the GKE cluster. Against the live 25-resource state, the baseline read-only plan returned detailed exit 2 and proposed one update to the legacy private endpoint attribute. The pinned 6.40.0 provider derives this attribute from the public endpoint setting. The explicit DNS endpoint and disabled IP endpoints were already verified.

Added direct GKE dependencies for both sets of IAM bindings. Ignored changes only on the derived legacy attribute. The unchanged graph assertion passed for both resources. Fresh format and schema validation passed, and the unrestricted read-only plan returned detailed exit 0 against all 25 addresses. Its planned values retained private workers, DNS access and disabled IP endpoints. No provider resource was written during reconciliation. Candidate main.tf SHA-256: 29099004a117ac27495510153bc7bf39b0856e43fb05d08f4f95bdc4496ba1e6.

### Live GKE workload identity and storage fixtures

Codex ran four one-shot Python 3.12 pods in the authorized private-node cluster from 2026-12-01T14:58:44Z through 2026-12-01T14:59:54Z. The GKE DNS control plane admitted each pod under its dedicated Kubernetes service account. The probes used GKE workload identity from the pod metadata server. Overall runtime check and cleanup exited 0. Probe SHA-256 was 7be36b085bae53b157895970f4a1f1aa75b7ae0c4db389a9d5d87f050c741543 and the OCI image was docker.io/library/python@sha256:c5ba3deef00c7758561a0f03c26f44f10589263d40e732b8748e0d1f38f6dd89.

| Scope | Observed outcome |
|---|---|
| FastAPI service account | HTTP 200 and matching synthetic bytes on its three Secret Manager versions, HTTP 403 on both monitoring versions and bucket upload. |
| Prometheus service account | HTTP 200 and matching synthetic bytes on its two versions, HTTP 403 on the three inference versions and bucket upload. |
| Evaluation writer | HTTP 403 on all five secret versions. HTTP 200 for create-if-absent. HTTP 403 for read, unconditional overwrite and delete on the exact fixture object. |
| Evaluation reader | HTTP 403 on all five secret versions. HTTP 200 for the writer's object and an exact content match to the original fixture after the denied mutations. |

All 27 expected results matched. The runner verified both test namespaces absent, all five synthetic versions destroyed and the fixture generation absent from live and archived object listings. The bucket's configured seven-day soft-delete policy retained one soft-deleted synthetic object. All tests used disposable values. The approved cluster, secret containers and evidence bucket remained in service.

AC-04 is covered by the live permissions, versioning and cleanup receipt. AC-02 still needs the authorized GKE-to-Cloudflare HTTPS proof. AC-03 still needs the temporary Access route and credential rotation.

### Initial Cloudflare transport fixture

On 2026-12-01 from 17:27:42 UTC through 17:30:15 UTC, Codex brought up the DEI-63 CPU-only stub, a dedicated outbound tunnel, two scoped Access apps and service tokens, and the exact proxied hostname. The connector configuration required a separate JWT audience for inference and monitoring. The local fixture published zero ports. The two authorized GKE probes reached the Cloudflare edge over TLS and received HTTP 403 with CF-Ray. Cloudflare Security Events matched both routes at 14:29 local time and reported Browser Integrity Check with action Block. Access credential validity and rotation were not demonstrated by these responses.

The fixture runner exited 1 and verified cleanup of all test DNS, Access apps, service credentials, tunnel, Docker resources, GKE namespaces and test secret versions. The planned retry requires an explicitly approved narrow Configuration Rule for the synthetic hostname, the four fixture paths and the probe client. The rule would change only Browser Integrity Check on matching requests. [Cloudflare configuration rule settings](https://developers.cloudflare.com/rules/configuration-rules/settings/#browser-integrity-check)

### Scoped Browser Integrity Check retry

Katherine authorized the temporary Browser Integrity Check rule. The dashboard showed the rule Active with an exact test hostname match, the four fixture paths and the GKE probe user agent. The second attempt ran between 17:46:27 and 17:49:25 UTC on 2026-12-01. Both GKE probes again reached Cloudflare. They returned HTTP 403 with CF-Ray and a challenge header. The sampled events for the two routes reported Security level, Managed Challenge, rule iuam. The rule was then Disabled in the dashboard, and the runner verified cleanup of the temporary DNS, Access resources, tunnel, pods, namespaces and secret versions. The challenged run exited 1. AC-02 and AC-03 remain partial and pending respectively.

### Accepted Cloudflare access, rotation and teardown from GKE

Codex ran the isolated test on 2026-12-01 from 17:54:51 through 17:58:44 UTC. The Cloudflare dashboard showed both Browser Integrity Check and Under Attack overrides limited to the exact synthetic hostname, its four approved paths and the GKE test client. Both overrides were authorized. The two Access applications and their distinct connector JWT audiences remained enforced. Docker published no host ports. The Python 3.12 probe validated TLS and required CF-Ray. Runner SHA-256: cd73d1dcf3c5f344161b2cf6f9c419fe57f25f199250b8ed957de3092b44cd27.

| GKE workload | With the original tokens and overlapping replacement policies | After revocation |
|---|---|---|
| FastAPI identity | Models and synthetic completion returned HTTP 200. The monitoring route rejected this token with HTTP 403. The replacement token reached models with HTTP 200 before the original was revoked. | Models and synthetic completion returned HTTP 200 with the replacement. Both the crossed monitoring call and the retired token returned HTTP 403. |
| Prometheus identity | Health and metrics returned HTTP 200. The inference route rejected this token with HTTP 403. The replacement token reached health with HTTP 200 before the original was revoked. | Health and metrics returned HTTP 200 with the replacement. Both the crossed inference call and the retired token returned HTTP 403. |

All 16 expected observations matched: ten successful responses and six edge denials. The runner confirmed both retired identities were absent from the Cloudflare provider inventory. All ten positive cases matched a received and handled event at the synthetic origin. The six denied requests yielded zero origin events. Runtime and cleanup exited 0.

Cloudflare read-back confirmed the scoped DNS record, two Access applications, four temporary service tokens and dedicated tunnel were removed. Kubernetes verified both temporary namespaces were absent, and all nine test secret versions were destroyed. The disposable Docker stack was absent. The dashboard confirmed the temporary configuration rule was removed and the three existing active configuration rules remained. The unlisted public DNS name no longer resolved in the final local query.

The authorized synthetic fixture covers the GKE outbound transport and workload identity portions of AC-02 and the Access rotation in AC-03. The real GitHub OIDC workflow exchange stays with the candidate workflow and integration observations already allocated in the train. DEI-64 owns the application and real GPU gateway through Cloudflare.
