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
