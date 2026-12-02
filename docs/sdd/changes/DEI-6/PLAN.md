# DEI-6 UNLu cloud implementation plan

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Epic: [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Anchor: DEI-6.

This is the common PLAN. Each linked SPEC is the sole editable acceptance source for its member. The approved course proposal names local k3s validation, GKE deployment with Terraform and Helm through GitHub Actions OIDC, Prometheus metrics, Alloy-to-Loki logs, Grafana correlation and versioned Cloud Storage evidence. This draft maps those commitments to the member acceptance contracts.

## Baseline and inputs

- UNLu `main` and `origin/main` matched locally at `d1a57abe85d3c16d4ef43d82c3a48adc9cfe6f85` when planning began. The index was empty. The only tracked edit was the maintainer's `AGENTS.md`. Preserve its existing bytes and exclude it from the train's staging unless separately authorized. Preserve classroom paths `app/`, `model/`, `pow/` and `contracts/`.
- The installed Alexandria CLI identifies itself as `0.1.0-dev.0 revision unavailable`. Existing workspace validation passed. The update could not stage beside the executable in the sandbox and reinstall declined the existing tracked edit. The installed skill set was available for planning. Keep the existing tree and binary while preparing this package.
- Jira returned all 14 train stories in To Do, and no cloud member in an open sprint. The exact child list and lifecycle scope are recorded below. Preparation is a draft activity. Verify the applicable admission profile before active execution and leave tracker/sprint states untouched during planning.
- CDKE PR [#2](https://github.com/kathesama/cdke-models-api-service/pull/2) and [#4](https://github.com/kathesama/cdke-models-api-service/pull/4) are merged. DEI-62 and DEI-63 are Done. The source inventory identifies historical CDKE commit `f9403c44176436d127f6b4afdb08d3036e380c19`. The local commit and DEI-36 seal blob resolve. The final questions were kept sealed during planning.
- DEI-63 used a temporary synthetic origin with local Bruno. The measured 60.192-second client cancellation and 125.189-second edge 524 describe that run. Its hostname and credentials were retired. Obtain the pinned `bruno/` collection at `bb80f9fcf2bb88610ab439ac55ee9ce665c47df7` in DEI-64 and record source and target identity. Only DEI-64 can produce measurements for the real GKE and RTX 5090 path.
- GitHub confirmed this repository is public. On the published `main`, `gh workflow run ci.yml --repo kathesama/infra-cloud-unlu-aguirre --ref main` returned HTTP 422 because `workflow_dispatch` is absent. It created no run. The [last observed push run](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/45745797515) on the base above completed both tests, builds and OIDC-publish jobs. This is observed course baseline evidence. Candidate CDKE CI and the GKE deploy remain unexecuted.
- Existing implementation references are `Makefile`, `terraform/modules/gke/`, `terraform/envs/dev/`, `helm/charts/servicio-patron/`, `observability/kube-prometheus-stack-values.yaml`, `observability/alloy-logs.alloy`, `observability/loki-values.yaml`, `loadtest/k6-job.yaml` and `.github/workflows/`. Keep the baseline paths intact and reuse their applicable patterns. There is no existing CDKE service directory or CDKE-specific runner in UNLu. Proposed destinations and validators that will be created by this train are identified below.
- Windows discovery resolved Python, pytest, Docker, kubectl and Make. Helm, k3d, Terraform/OpenTofu and gcloud did not resolve on the Windows PATH checked. WSL distribution discovery hit the current sandbox's access restriction. Confirm the actual authorized WSL or equivalent runner with `make doctor` and version checks before GKE execution. No cloud inventory, provision, benchmark or runtime success is assumed.

### Course proposal traceability

| Commitment | Owning SPEC and validation |
|---|---|
| k3s validation before the first GKE application rollout | DEI-69 AC-04 creates the local receipt consumed by DEI-64 AC-01. |
| Deploy to GKE through Terraform, Helm and GitHub Actions OIDC | DEI-69 AC-02 owns workflow changes and CI receipt. DEI-68 AC-02 owns the deployment identity. DEI-64 AC-01 owns the authorized live rollout. |
| Prometheus metrics, Alloy/Loki logs and Grafana correlation | DEI-12 AC-01, DEI-12 AC-02 and DEI-12 AC-04. |
| Versioned Cloud Storage configuration and evaluations | DEI-68 AC-01 and DEI-68 AC-04 own cost, bucket and identities. DEI-9 AC-05 owns the archive. DEI-70 AC-02 and DEI-70 AC-03 report cost and evidence. |

## Train order and member contracts

| Order | Member/spec | Predecessor input and checkpoint |
|---|---|---|
| 1 | [DEI-71 SPEC](../DEI-71/SPEC.md) · Prepare the traceable RAG port to UNLu | DEI-56 extraction inventory, DEI-62, DEI-63 and DEI-36. |
| 2 | [DEI-68 SPEC](../DEI-68/SPEC.md) · Establish secure GKE and link identities | DEI-71. Cloud actions require explicit resource and cost approval. |
| 3 | [DEI-65 SPEC](../DEI-65/SPEC.md) · Persist CDKE state in PostgreSQL | DEI-68 platform and namespace. |
| 4 | [DEI-7 SPEC](../DEI-7/SPEC.md) · Construct CKAN corpus versions and enrichment | DEI-71 archive, DEI-65 persistence and DEI-36 development identity. |
| 5 | [DEI-66 SPEC](../DEI-66/SPEC.md) · Run E5 in GKE and rebuild indexes | DEI-7 manifests, DEI-65 PVC and DEI-68 workload identity. |
| 6 | [DEI-8 SPEC](../DEI-8/SPEC.md) · Implement hybrid retrieval | DEI-66 E5/indexes, DEI-65 PostgreSQL, DEI-36 development set. |
| 7 | [DEI-6 SPEC](../DEI-6/SPEC.md) · Implement the CDKE API and orchestration | DEI-7 corpus/enrichment, DEI-8 retrieval, DEI-62 contract and DEI-63 transport handoff. |
| 8 | [DEI-69 SPEC](../DEI-69/SPEC.md) · Verify CI/CD and k3s | DEI-6 application, DEI-68 OIDC identity, DEI-71 port inputs. |
| 9 | [DEI-64 SPEC](../DEI-64/SPEC.md) · Deploy and verify the hybrid flow | DEI-68 identities and approval, DEI-65 through DEI-8, DEI-6, DEI-69 CI and k3s, DEI-62 and DEI-63. |
| 10 | [DEI-12 SPEC](../DEI-12/SPEC.md) · Instrument observability and alerts | DEI-64 real link and DEI-68 identities. |
| 11 | [DEI-67 SPEC](../DEI-67/SPEC.md) · Scale the API with KEDA | DEI-12 metric and Prometheus source, DEI-64 deployed app. |
| 12 | [DEI-14 SPEC](../DEI-14/SPEC.md) · Execute the fixed load matrix | DEI-64 real link, DEI-67 control/restore, DEI-69 runnable checks and DEI-59 calibrated gateway profile. |
| 13 | [DEI-9 SPEC](../DEI-9/SPEC.md) · Run the frozen final evaluation | DEI-36 seal, DEI-7/8/66 frozen corpus and indices, DEI-64 real link, DEI-69 runner, DEI-68 artifact bucket and DEI-71 restricted handoff. |
| 14 | [DEI-70 SPEC](../DEI-70/SPEC.md) · Deliver the final TP report | DEI-71, DEI-62/63 handoff, DEI-64 RAG proofs, DEI-65/66, DEI-12/67, DEI-14 and DEI-9. |

DEI-6 owns the planning anchor. DEI-71 is the first implementation member. Confirm the archive/seal controls in DEI-71 before copying or materializing development inputs. The approved platform baseline is established in DEI-68 before the real PostgreSQL and E5 checks. DEI-7 creates the manifests consumed by DEI-66, which owns the real GKE index build. DEI-8 can validate retrieval independently before the FastAPI composition in DEI-6. DEI-69 stages CI and validates the complete application on isolated k3s before DEI-64 uses the candidate GitHub deployment workflow to roll out the application in GKE. DEI-68, DEI-65 and DEI-66 may establish the approved platform and internal data dependencies before that application rollout. Each member closes its local evidence gate before beginning its successor. Run consolidated independent QA and CR after DEI-70, with every member's actual evidence.

### Jira subtask mapping

| Subtask | Member | Classification | Qualified AC or rationale |
|---|---|---|---|
| [DEI-42](https://kathesama.atlassian.net/browse/DEI-42) | DEI-65 | In scope | DEI-65 AC-01, DEI-65 AC-02, DEI-65 AC-03 |
| [DEI-31](https://kathesama.atlassian.net/browse/DEI-31) | DEI-7 | In scope | DEI-7 AC-01 |
| [DEI-32](https://kathesama.atlassian.net/browse/DEI-32) | DEI-7 | In scope | DEI-7 AC-02, with real GKE indexing in DEI-66 |
| [DEI-33](https://kathesama.atlassian.net/browse/DEI-33) | DEI-7 | In scope | DEI-7 AC-03, with reevaluation in DEI-6 |
| [DEI-25](https://kathesama.atlassian.net/browse/DEI-25) | DEI-66 | In scope | DEI-66 AC-01, DEI-66 AC-02, DEI-66 AC-03 |
| [DEI-34](https://kathesama.atlassian.net/browse/DEI-34) | DEI-8 | In scope | DEI-8 AC-01 |
| [DEI-35](https://kathesama.atlassian.net/browse/DEI-35) | DEI-8 | In scope | DEI-8 AC-02, DEI-8 AC-03 |
| [DEI-27](https://kathesama.atlassian.net/browse/DEI-27) | DEI-6 | No implementation impact | Historical local planning approval, preserved as Done. |
| [DEI-28](https://kathesama.atlassian.net/browse/DEI-28) | DEI-6 | In scope | DEI-6 AC-01 |
| [DEI-29](https://kathesama.atlassian.net/browse/DEI-29) | DEI-6 | In scope | DEI-6 AC-02, DEI-6 AC-03 |
| [DEI-30](https://kathesama.atlassian.net/browse/DEI-30) | DEI-6 | In scope | DEI-6 AC-02, DEI-6 AC-03, DEI-6 AC-04 |
| [DEI-50](https://kathesama.atlassian.net/browse/DEI-50) | DEI-69 | In scope | DEI-69 AC-01, DEI-69 AC-02, DEI-69 AC-03, DEI-69 AC-04 |
| [DEI-47](https://kathesama.atlassian.net/browse/DEI-47) | DEI-12 | In scope | DEI-12 AC-01, DEI-12 AC-02, DEI-12 AC-04 |
| [DEI-48](https://kathesama.atlassian.net/browse/DEI-48) | DEI-12 | In scope | DEI-12 AC-03 |
| [DEI-45](https://kathesama.atlassian.net/browse/DEI-45) | DEI-67 | In scope | DEI-67 AC-01, DEI-67 AC-02 |
| [DEI-52](https://kathesama.atlassian.net/browse/DEI-52) | DEI-14 | In scope | DEI-14 AC-01 |
| [DEI-53](https://kathesama.atlassian.net/browse/DEI-53) | DEI-14 | In scope | DEI-14 AC-02 |
| [DEI-36](https://kathesama.atlassian.net/browse/DEI-36) | DEI-9 | No implementation impact | Historical seal is an input verified by DEI-9 AC-01. Keep the Jira item Done. |
| [DEI-37](https://kathesama.atlassian.net/browse/DEI-37) | DEI-9 | In scope | DEI-9 AC-01, DEI-9 AC-02, DEI-9 AC-04 |
| [DEI-38](https://kathesama.atlassian.net/browse/DEI-38) | DEI-9 | In scope | DEI-9 AC-02, DEI-9 AC-04, DEI-9 AC-05 |
| [DEI-39](https://kathesama.atlassian.net/browse/DEI-39) | DEI-9 | In scope | DEI-9 AC-03, DEI-9 AC-04 |

The local planning and seal subtasks DEI-27 and DEI-36 stay historical Done. DEI-21 is historical under the replaced local story. Admit and read back technical child transitions only when explicitly authorized, and retain each child receipt or gap. Do not use child status as behavioral evidence.

## Implementation mapping

| SPEC AC | Planned destination | Work and validation boundary |
|---|---|---|
| DEI-71 AC-01 | `docs/architecture/cdke-port-inventory.md` | Document and trace the reviewed input. |
| DEI-71 AC-02 | `docs/architecture/cdke-port-inventory.md` | Document and trace the reviewed input. |
| DEI-71 AC-03 | `docs/architecture/cdke-port-inventory.md` | Document and trace the reviewed input. |
| DEI-68 AC-01 | `terraform/envs/cdke-dev/`, `docs/operations/cdke-cloud-runbook.md` | Review approved cost and runtime scope, including bucket retention and versions. |
| DEI-68 AC-02 | `terraform/envs/cdke-dev/`, `.github/workflows/deploy.yml`, `helm/charts/cdke/templates/identities.yaml` | Verify the existing GitHub OIDC deploy trust and independent Kubernetes workload permissions. |
| DEI-68 AC-03 | `docs/operations/cdke-cloud-runbook.md`, `terraform/envs/cdke-dev/` | Capture a live receipt on the authorized environment. |
| DEI-68 AC-04 | `terraform/envs/cdke-dev/`, `helm/charts/cdke/templates/identities.yaml` | Review bucket IAM and verify storage access with harmless fixtures. |
| DEI-65 AC-01 | `helm/charts/cdke/templates/postgres.yaml`, `services/cdke/db/migrations/` | Capture a live receipt on the authorized environment. |
| DEI-65 AC-02 | `services/cdke/db/`, `docs/operations/cdke-cloud-runbook.md` | Capture a live receipt on the authorized environment. |
| DEI-65 AC-03 | `services/cdke/db/migrations/`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-7 AC-01 | `docs/data/cdke-ckan-inventory.md`, `services/cdke/corpus/manifests/` | Document and trace the reviewed input. |
| DEI-7 AC-02 | `services/cdke/src/cdke/corpus/`, `services/cdke/corpus/manifests/`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-7 AC-03 | `services/cdke/src/cdke/corpus/`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-66 AC-01 | `services/cdke/src/cdke/embeddings/`, `helm/charts/cdke/templates/e5.yaml`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-66 AC-02 | `services/cdke/src/cdke/corpus/`, `helm/charts/cdke/templates/index-job.yaml` | Capture a live receipt on the authorized environment. |
| DEI-66 AC-03 | `helm/charts/cdke/values.yaml`, `docs/operations/cdke-cloud-runbook.md` | Capture a live receipt on the authorized environment. |
| DEI-8 AC-01 | `services/cdke/src/cdke/retrieval/`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-8 AC-02 | `services/cdke/src/cdke/retrieval/`, `services/cdke/tests/`, `services/cdke/evaluation/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-8 AC-03 | `services/cdke/src/cdke/retrieval/`, `services/cdke/prompts/`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-6 AC-01 | `services/cdke/src/cdke/api/`, `services/cdke/openapi.yaml`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-6 AC-02 | `services/cdke/src/cdke/orchestration/`, `services/cdke/src/cdke/gateway/`, `services/cdke/prompts/`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-6 AC-03 | `services/cdke/src/cdke/orchestration/`, `services/cdke/src/cdke/corpus/`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-6 AC-04 | `services/cdke/src/cdke/gateway/`, `services/cdke/src/cdke/api/`, `services/cdke/openapi.yaml`, `services/cdke/tests/`, `docs/operations/cdke-cloud-runbook.md` | Use a focused RED before the behavior change, then unchanged GREEN. Version the error in OpenAPI and document operator reconciliation. |
| DEI-69 AC-01 | `.github/workflows/ci.yml`, `services/cdke/tests/`, `services/cdke/pyproject.toml`, `Makefile` | Keep the course jobs and add candidate test selectors. |
| DEI-69 AC-02 | `.github/workflows/ci.yml`, `.github/workflows/deploy.yml`, `services/cdke/Dockerfile`, `helm/charts/cdke/`, `docs/adr/cdke-cloud-delivery.md` | Extend the existing workflows and record the observed hosted runner or evidenced billing exception. |
| DEI-69 AC-03 | `.github/pull_request_template.md`, `docs/sdd/changes/DEI-6/` | Define and exercise the public pre-push evidence gate before any candidate branch publication. |
| DEI-69 AC-04 | `helm/charts/cdke/values-k3s.yaml`, `Makefile`, `services/cdke/tests/`, `docs/operations/cdke-cloud-runbook.md` | Run in an isolated k3d cluster before the GKE rollout. |
| DEI-64 AC-01 | `.github/workflows/deploy.yml`, `helm/charts/cdke/`, `terraform/envs/cdke-dev/`, `services/cdke/` | Apply the approved workflow and use the k3s receipt plus the published candidate digest. |
| DEI-64 AC-02 | `docs/operations/cdke-cloud-runbook.md`, `services/cdke/src/cdke/gateway/`, `helm/charts/cdke/` | Capture a live receipt on the authorized environment. |
| DEI-64 AC-03 | `services/cdke/tests/`, `helm/charts/cdke/`, `docs/operations/cdke-cloud-runbook.md` | Capture a live receipt on the authorized environment. |
| DEI-64 AC-04 | `helm/charts/cdke/`, `services/cdke/tests/`, `docs/operations/cdke-cloud-runbook.md` | Capture a live receipt on the authorized environment. |
| DEI-12 AC-01 | `services/cdke/src/cdke/telemetry.py`, `services/cdke/tests/`, `observability/cdke/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-12 AC-02 | `observability/cdke/`, `helm/charts/cdke/` | Capture a live receipt on the authorized environment. |
| DEI-12 AC-03 | `observability/cdke/` | Capture a live receipt on the authorized environment. |
| DEI-12 AC-04 | `observability/alloy-logs.alloy`, `observability/loki-values.yaml`, `observability/kube-prometheus-stack-values.yaml`, `observability/cdke/` | Add scoped collection and a Grafana log-to-metric jump while preserving coursework settings. |
| DEI-67 AC-01 | `helm/charts/cdke/templates/scaled-object.yaml`, `observability/cdke/`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-67 AC-02 | `helm/charts/cdke/`, `loadtest/cdke/` | Capture a live receipt on the authorized environment. |
| DEI-14 AC-01 | `loadtest/cdke/`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-14 AC-02 | `loadtest/cdke/`, `docs/operations/cdke-cloud-runbook.md` | Capture a live receipt on the authorized environment. |
| DEI-9 AC-01 | `services/cdke/evaluation/`, `services/cdke/prompts/`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-9 AC-02 | `services/cdke/evaluation/`, `services/cdke/tests/` | Use a focused RED before the behavior change, then unchanged GREEN. |
| DEI-9 AC-03 | `services/cdke/evaluation/`, `docs/operations/cdke-cloud-runbook.md` | Capture a live receipt on the authorized environment. |
| DEI-9 AC-04 | `services/cdke/evaluation/`, `docs/sdd/changes/DEI-6/evidence/` | Capture a live receipt on the authorized environment. |
| DEI-9 AC-05 | `services/cdke/evaluation/`, `services/cdke/tests/`, `docs/operations/cdke-cloud-runbook.md` | Archive sanitized versioned artifacts and verify object identities independently. |
| DEI-70 AC-01 | `docs/reports/cdke-final-report.md` | Document and trace the reviewed input. |
| DEI-70 AC-02 | `docs/reports/cdke-final-report.md`, `docs/operations/cdke-cloud-runbook.md` | Document and trace the reviewed input. |
| DEI-70 AC-03 | `docs/reports/cdke-final-report.md` | Document and trace the reviewed input. |

### Runtime and design decisions

- Place the academic application under `services/cdke/` and its chart under `helm/charts/cdke/`. Use a dedicated `terraform/envs/cdke-dev/` if the cloud preflight confirms an isolated root is appropriate. Reuse the existing GKE, network and registry modules only where their options meet the approved cloud scope and preserve existing callers. Use a single internal PostgreSQL service and one separate E5 CPU Deployment with an internal Service.
- Keep application policy in the orchestration/use-case layer, with ports for retrieval, the gap/writer/source path and generation. Put FastAPI DTOs, PostgreSQL, E5 HTTP and Cloudflare transport in adapters and compose them at the application entry point. Reuse the pinned historical code and tests through the DEI-71 inventory. Prefer in-process orchestration and native PostgreSQL transactional/version boundaries over extra framework layers, queues or search infrastructure.
- Put the consumer OpenAPI under `services/cdke/openapi.yaml`. Keep the merged gateway's OpenAI-compatible JSON contract as an upstream input. Verify its typed errors and request identity. The gateway receives authorized text prompts and selected public evidence over HTTPS. The index and mutable state stay in GKE. Restrict generation and monitoring identities and use the approved no-inbound-origin topology. The initial 60-second consumer budget is verified against the real path and queue, with the measured edge timeout treated as a dependency observation.
- For DEI-6 AC-04, measure PostgreSQL COMMIT and acknowledgement latency under representative concurrent development load to select and record a persistence reserve. Apply the remaining budget check before submitting COMMIT and keep the existing database-side cutoff. Track whether COMMIT may have been submitted so the handler distinguishes known abort from an unconfirmed outcome. Keep the original request ID in the HTTP response and its durable request event after a committed write. Reconcile through existing operator access. A missing event while a transaction may still be running leaves the outcome unresolved. Use the existing synchronous path and include rollback and known-success read-back.
- Require scope and cost acceptance before any provider provisioning, tunnel publication or resource mutation. Prepare a read-only inventory and isolated IaC preview, with project/region/zone, sizing, disk and registry, egress/NAT only where needed, secret operations, monitoring costs and the versioned artifact bucket (retained bytes and generations, operations, retrieval/egress and retention), expected hours and teardown bound. Record the estimate and billable resource limits. Keep state/values containing secrets outside Git. An unchanged local plan approval covers the bounded local delivery operations below. A separate explicit provider approval identifies the exact plan and resources to apply, plus ownership and cleanup.
- Use GKE namespace `cdke` in the isolated candidate environment. Plan probes and manifest names around it. Preserve PVCs unless a specific approved ephemeral instance has a separate cleanup authorization. Restore with an isolated target and record successful post-rollback smoke. Before changing an authorized existing Cloudflare route, inventory baseline, enable Access first, use per-route credentials and deny-by-default behavior, and require a separate permanent host identity from the retired spike.
- Keep local k3s validation via the existing `make k3d-up` and Helm/k3s conventions on a uniquely named scratch cluster. Import only the candidate images and use fixtures, the local E5/PostgreSQL path and a generation stub. Capture rollout, readiness, representative RAG and rollback evidence. Clean up only this scratch cluster. Treat the actual GKE rollout and GPU proof separately.
- UNLu uses [standard GitHub-hosted runners for public repositories](https://docs.github.com/en/actions/concepts/billing-and-usage). Extend `ci.yml` for validation and image smoke, and `deploy.yml` for the authorized CDKE Terraform and Helm target. Retain course triggers and behavior. Before the new CI dispatch trigger is on the default branch, observe candidate jobs through a train-scoped `push` validation trigger or the existing pull-request trigger. The candidate validation event has no GCP token, registry publication or apply. Keep existing classroom publishing limited to its current main/tag paths. GitHub only accepts a new [manual workflow trigger after default-branch registration](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow). Record the later manual verification separately from the pre-rollout gate. Never dispatch the existing course deployment just to test runner availability.
- For cloud deployment, keep the existing workflow's `workload_identity_provider` and approved deploy service-account binding. Validate workflow/ref or environment conditions, minimum permission and no static keys. Protect the CDKE deployment target behind the exact approved scope, cost and branch/digest and separate environment gate. Provisioning authorization covers mutations only on the approved target. If GitHub actually refuses hosted execution because of account billing, record the observed error and equivalent local-check limits in the delivery ADR. A substitute live Terraform/Helm deployment requires its own explicit authority. A missing trigger or workflow error is resolved as workflow configuration.
- Provision a private, versioned artifact bucket with uniform access and public access prevention. Use distinct GKE writer and reader identities. The writer receives a create-only binding. Use an immutable layout such as `configs/<version>/` and `evaluations/<version>/<run-id>/<cell>/metadata.json` with a no-overwrite precondition. Validate versioning and IAM with fixtures first. Store sanitized configuration and results, keeping sealed text and credentials out of keys, payloads, artifact metadata and logs.
- For Grafana, use the structured request ID in Loki to find a request and carry bounded namespace, service, outcome and time-window values to Prometheus panels. The request's elapsed time comes from its event. Prometheus panels show metrics for that matching window and service. Keep IDs out of Prometheus and Loki indexed labels. Reuse the existing Alloy and Loki settings through a CDKE-scoped overlay and capture a development correlation from Grafana.

### Engineering Rule Packs

| Pack | Selection | Reason | Active Obligations | Required Validation Impact |
|---|---|---|---|---|
| clean-architecture.mini.md | Selected | CDKE policy and transport isolation | CA-01, CA-02, CA-03 | Inspect DEI-6 AC-01 through AC-04 import direction, ports and testable use cases. |
| clean-code.mini.md | Not selected | Covered by the standard review and module scope | N/A | N/A |
| code-complete.mini.md | Not selected | Existing development discipline covers construction checks | N/A | N/A |
| domain-driven-design.mini.md | Not selected | No new domain model beyond CDKE gap policy | N/A | N/A |
| domain-driven-design-distilled.mini.md | Not selected | Approved architecture names the boundaries | N/A | N/A |
| implementing-domain-driven-design.mini.md | Not selected | No aggregates or new event model | N/A | N/A |
| patterns-of-enterprise-application-architecture.mini.md | Not selected | Use existing ports and PostgreSQL transactions | N/A | N/A |
| a-philosophy-of-software-design.mini.md | Not selected | Existing seams and planned ownership are sufficient | N/A | N/A |
| refactoring.mini.md | Not selected | This port changes deployment and integration behavior | N/A | N/A |
| refactoring-guru.mini.md | Not selected | Port scope is defined by reviewed behavior | N/A | N/A |
| working-effectively-with-legacy-code.mini.md | Selected | Source archaeology and historical characterization | WELC-01, WELC-02, WELC-03 | DEI-71 AC-01 records old assets and seams. DEI-69 AC-01 reproduces applicable fixtures and checks cleanup of test-only hooks. |
| the-pragmatic-programmer.mini.md | Not selected | Approved SDD and evidence gates cover drift | N/A | N/A |
| release-it.mini.md | Selected | Dependencies, overload, replay and rollback | REL-01, REL-02, REL-03 | DEI-6 AC-04 and DEI-64 AC-04 test dependency timeout/failure and recovery. DEI-7 AC-03 tests replay and idempotency. DEI-14 AC-02 records overload and backpressure. |
| data-intensive.mini.md | Selected | Authoritative data, replay and versioned projections | DI-01, DI-02, DI-03 | DEI-65 AC-03 and DEI-7 AC-02 own versioned schema, replay and index provenance. DEI-9 AC-01 checks assignment and immutability. |

Loaded design lenses cover backend/API and OpenAPI, data consistency, deployment, operational security and evidence. No browser UI or design-system change is in this train.

## Validation plan

Execute the intended selectors only after their test entry points exist, from the documented UNLu runner. The automated selectors below name proposed test modules where the cases will be authored. Observe behavior-specific RED before modifying the implementation, keep the same assertions at GREEN, and record the fresh regression. A missing dependency or a setup crash does not count. For ports that already satisfy an assertion, capture the historical/current behavior and only claim a passing characterization with provenance. Non-executable records receive their specifically named review rather than a synthetic test.

| SPEC AC | Test or review selection | Expected RED, baseline or evidence |
|---|---|---|
| DEI-71 AC-01 | Named non-executable review | Inventory and provenance review. Compare the representative source blobs to the extraction record and ensure each component has an owner. |
| DEI-71 AC-02 | Named non-executable review | Publication hygiene and source integrity review. Candidate with a missing digest, private path or credential is withheld. |
| DEI-71 AC-03 | Named non-executable review | Seal and access review. Modified hash or an exposed final file blocks the port. |
| DEI-68 AC-01 | Named non-executable review | Provider change and cost review. Approval identifies the Terraform plan, limits, owner and teardown window before any apply. |
| DEI-68 AC-02 | Runtime Check Contract below | Authorized GKE identity and egress check. Confirm native IAM access by identity, expected denial and separation using harmless test secrets, and record credential-free output. |
| DEI-68 AC-03 | Runtime Check Contract below | Authorized Cloudflare and GKE rotation rehearsal. Read back new and revoked identity states, validate inference/monitor separation with a synthetic identity probe and repeat against the real path in DEI-64. |
| DEI-68 AC-04 | Runtime Check Contract below | Prove the bucket policy, versioning, allowed create and read, and denied overwrite, deletion and unauthorized access. |
| DEI-65 AC-01 | Runtime Check Contract below | GKE schema and PVC check. Record the migration version, schema objects and an internal-only reachability observation. |
| DEI-65 AC-02 | Runtime Check Contract below | GKE persistence and isolated restore drill. Capture restart identities and matching restore evidence without printing data values. |
| DEI-65 AC-03 | `python -B -m pytest services/cdke/tests/test_dei_65.py -k ac03` (planned selector) | Expected RED on missing pgvector/schema or incorrect version separation, with identical replay tests at GREEN. |
| DEI-7 AC-01 | Named non-executable review | CKAN provenance and license review. Entries without verifiable identity or authority are excluded and reported. |
| DEI-7 AC-02 | `python -B -m pytest services/cdke/tests/test_dei_7.py -k ac02` (planned selector) | Expected RED on duplicate records, unstable manifest digests or a destructive reload. Test fixture and representative approved metadata. |
| DEI-7 AC-03 | `python -B -m pytest services/cdke/tests/test_dei_7.py -k ac03` (planned selector) | Expected RED when a failed lookup mutates a base version, an identical lookup duplicates writes, or final-mode input makes an enrichment call. |
| DEI-66 AC-01 | `python -B -m pytest services/cdke/tests/test_dei_66.py -k ac01` (planned selector) | Expected RED on incorrect prefix, non-unit embedding, unexpected vector shape or unpinned artifact identity. |
| DEI-66 AC-02 | Runtime Check Contract below | GKE index rebuild and tunnel-independent E5 check. Observe both index completions and successful embedding while generation is unavailable. |
| DEI-66 AC-03 | Runtime Check Contract below | GKE E5 sizing run. Capture request latency, observed peak memory, requests/limits and environment. |
| DEI-8 AC-01 | `python -B -m pytest services/cdke/tests/test_dei_8.py -k ac01` (planned selector) | Expected RED on lexical-only or vector-only loss, unstable ranking ties or cross-version retrieval. |
| DEI-8 AC-02 | `python -B -m pytest services/cdke/tests/test_dei_8.py -k ac02` (planned selector) | Expected RED for a confused threshold-boundary classification, operational error treated as insufficiency, or final input accepted by the calibration selector. |
| DEI-8 AC-03 | `python -B -m pytest services/cdke/tests/test_dei_8.py -k ac03` (planned selector) | Expected RED when selection changes between models, a source marker is lost, or overflow reaches generation. Confirm real evidence fits both templates in development before final freeze. |
| DEI-6 AC-01 | `python -B -m pytest services/cdke/tests/test_dei_6.py -k ac01` (planned selector) | Expected RED on missing API contract, schema or request ID mismatch. Compare generated OpenAPI and request-level tests against the approved contract. |
| DEI-6 AC-02 | `python -B -m pytest services/cdke/tests/test_dei_6.py -k ac02` (planned selector) | Expected RED if wrong evidence enters the prompt, a fabricated citation is accepted, or generation identity is lost. |
| DEI-6 AC-03 | `python -B -m pytest services/cdke/tests/test_dei_6.py -k ac03` (planned selector) | Expected RED for a second reevaluation, post-enrichment false abstention, or evaluation-mode enrichment. |
| DEI-6 AC-04 | Focused deadline and commit-outcome tests in `services/cdke/tests/` | Expected RED if the route reports a known abort for an in-flight COMMIT or exceeds the total deadline. With an injected deadline, verify insufficient reserve, confirmed rejection, delayed or lost acknowledgement, and timely success. Exercise PostgreSQL with disposable fixtures and verify durable absence after rejection, a committed event correlated by request ID, and read-only evaluation. Retain the breaker, no-partial-response, capacity and context regressions. |
| DEI-69 AC-01 | `python -B -m pytest services/cdke/tests/test_dei_69.py -k ac01` (planned selector) | Expected RED from a broken contract or missing selection. Keep the course test and image jobs against their actual original paths. |
| DEI-69 AC-02 | Runtime Check Contract below | Observe candidate test/build jobs on a hosted runner and inspect cloud workflow wiring. Billing fallback requires observed cause and ADR evidence. |
| DEI-69 AC-03 | Named non-executable review | Public push checklist and active PR template review. Validate outgoing commits and every evidence class before publication. |
| DEI-69 AC-04 | Runtime Check Contract below | Observe local k3s rollout before GKE, request with a traced citation, rollback and cleanup. |
| DEI-64 AC-01 | Runtime Check Contract below | GKE deploy and readiness smoke. Record image digests, rendered release input and successful health/readiness separately from generation. |
| DEI-64 AC-02 | Runtime Check Contract below | GKE-to-real-gateway transport checks. Capture authorized paths, expected denials, no inbound exposure and observed consumer/edge timing. |
| DEI-64 AC-03 | Runtime Check Contract below | GKE integral RAG run. Retain three case receipts and prove the approved source has the cited record. |
| DEI-64 AC-04 | Runtime Check Contract below | GKE outage and rollback drill. Keep the database and approved shared resources intact and record the post-recovery query. |
| DEI-12 AC-01 | `python -B -m pytest services/cdke/tests/test_dei_12.py -k ac01` (planned selector) | Expected RED on missing metrics, exposed sensitive fields or incorrect request/outcome correlation. |
| DEI-12 AC-02 | Runtime Check Contract below | GKE Prometheus target and metrics identity check. Record target health and representative metric names, plus the expected credential separation. |
| DEI-12 AC-03 | Runtime Check Contract below | GKE alert exercise. Observe firing and resolved states for each rule. |
| DEI-12 AC-04 | Runtime Check Contract below | Recover the known request from Loki and navigate to the corresponding Prometheus window in Grafana. |
| DEI-67 AC-01 | `python -B -m pytest services/cdke/tests/test_dei_67.py -k ac01` (planned selector) | Expected RED on invalid query, missing metric, unbounded maximum or wrong scaling target. |
| DEI-67 AC-02 | Runtime Check Contract below | GKE KEDA response check. Record initial, ramp and settling observations plus fixed gateway settings. |
| DEI-14 AC-01 | `python -B -m pytest services/cdke/tests/test_dei_14.py -k ac01` (planned selector) | Expected RED on an absent/duplicate cell, wrong replica count or a rejection counted as throughput. |
| DEI-14 AC-02 | Runtime Check Contract below | GKE matrix run. Collect twelve per-cell receipts, symptoms by component and post-run restoration. |
| DEI-9 AC-01 | `python -B -m pytest services/cdke/tests/test_dei_9.py -k ac01` (planned selector) | Expected RED on changed seal, cross-corpus access, write capability, or a final input reaching any tuning or CKAN path. |
| DEI-9 AC-02 | `python -B -m pytest services/cdke/tests/test_dei_9.py -k ac02` (planned selector) | Expected RED on an incorrect metric denominator, missing metadata, injected score omission or loss of evaluator provenance. |
| DEI-9 AC-03 | Runtime Check Contract below | Development judge pilot. Capture independent context/identity attestations, round count, both score sets and kappa before freezing. |
| DEI-9 AC-04 | Runtime Check Contract below | Authorized final GKE matrix and masked scoring. Preserve each cell identity, independent score sets and honest invalidation/absence records. |
| DEI-9 AC-05 | Runtime Check Contract below | Verify approved per-version configs and sanitized per-run results and metadata, object read-back and older artifact preservation. |
| DEI-70 AC-01 | Named non-executable review | Check the three DEI-64 AC-03 cases and the DEI-64 AC-04 outage/recovery case against their four receipts. |
| DEI-70 AC-02 | Named non-executable review | Cross-check approved and observed GKE and bucket costs, object retention, operations, workflow and k3s outcome. |
| DEI-70 AC-03 | Named non-executable review | Reproducibility and publication review. Validate four-cell disposition, evidence links, limitations and no raw final questions or secrets. |

### Runtime Check Contract

Commands pointing at a proposed probe or manifest run only once that entry point exists in the named member and any provider action is authorized. Record the exact final command and exit code in the receipt.

| AC | Environment | Command | Observer | Timestamp | Expected outcome | Observed outcome |
|---|---|---|---|---|---|---|
| DEI-68 AC-02 | GKE and IAM | Approved provision runner, then workload-identity and outbound HTTPS probe. Confirm identity from both admitted Kubernetes service accounts. | Codex execution operator with the authorized environment | Pending execution | Authorized GKE identity and egress check. Confirm native IAM access by identity, expected denial and separation using harmless test secrets, and record credential-free output. | Pending execution |
| DEI-68 AC-03 | Approved Access hostname and GKE | Read back Secret Manager/Access identity metadata, then run replacement and revoked-credential probes against the controlled origin. | Codex execution operator with the authorized environment | Pending execution | Authorized Cloudflare and GKE rotation rehearsal. Read back new and revoked identity states, validate inference/monitor separation with a synthetic identity probe and repeat against the real path in DEI-64. | Pending execution |
| DEI-68 AC-04 | Authorized GKE identities and private Cloud Storage bucket | Read bucket configuration. Execute fixture creates and verification reads with the respective Workload Identity principals and negative access checks. | Codex execution operator with the authorized environment | Pending execution | Observe versioning, public access prevention, uniform IAM, permitted writes/read-back and denial of unauthorized reads/writes, overwrite and delete. | Pending execution |
| DEI-65 AC-01 | GKE internal namespace | `kubectl rollout status statefulset/cdke-postgres -n cdke`, then the approved migration/schema probe from an internal job. | Codex execution operator with the authorized environment | Pending execution | GKE schema and PVC check. Record the migration version, schema objects and an internal-only reachability observation. | Pending execution |
| DEI-65 AC-02 | GKE source PVC and isolated restore target | Approved backup/restore and pod replacement runbook. Compare recorded schema, counts and digests in the isolated target. | Codex execution operator with the authorized environment | Pending execution | GKE persistence and isolated restore drill. Capture restart identities and matching restore evidence without printing data values. | Pending execution |
| DEI-66 AC-02 | GKE E5, PostgreSQL and corpus jobs | Run the v0/v1 index jobs with the pinned manifests and check E5 from an internal probe during the controlled connector interruption. | Codex execution operator with the authorized environment | Pending execution | GKE index rebuild and tunnel-independent E5 check. Observe both index completions and successful embedding while generation is unavailable. | Pending execution |
| DEI-66 AC-03 | GKE CPU E5 pod | Run the development embedding probe and observe request latency and workload RAM via the authorized metrics source. | Codex execution operator with the authorized environment | Pending execution | GKE E5 sizing run. Capture request latency, observed peak memory, requests/limits and environment. | Pending execution |
| DEI-69 AC-02 | Standard GitHub runner or evidenced local billing contingency | After pre-push hygiene, use the candidate CI on authorized push or pull request. Inspect run/jobs and the wired deployment workflow. After default-branch registration retry the validation-only manual run. | Codex execution operator with the authorized environment | Pending execution | Candidate tests and build/smoke execute, classroom behavior remains intact and validation has no cloud writes. Record run URL, ref, jobs and conclusions, or exact billing refusal and local evidence. | Pending execution |
| DEI-69 AC-04 | Isolated local k3s cluster via k3d | Use the existing k3d Make targets with a unique cluster ID, import the candidate images and deploy the chart using `values-k3s.yaml`. Run fixture RAG, rollback smoke and cluster-only cleanup. | Codex execution operator with the authorized environment | Pending execution | Record Helm release, fixture citations, readiness, rollback and verified teardown before the first GKE application deployment. | Pending execution |
| DEI-64 AC-01 | GitHub Actions deployment and GKE CDKE namespace | Use the authorized `deploy.yml` job for the reviewed ref, release digest and GKE target, then observe rollout and internal health/readiness. | Codex execution operator with the authorized environment | Pending execution | Record prior k3s receipt, workflow/job run, OIDC trust identity, Terraform/Helm dispositions and running image digest. Document any separately authorized billing contingency. | Pending execution |
| DEI-64 AC-02 | GKE pod → Cloudflare → RTX 5090 | Use the pinned Bruno collection or its versioned equivalent with the real identity and deadlines, plus independent route and edge evidence. | Codex execution operator with the authorized environment | Pending execution | GKE-to-real-gateway transport checks. Capture authorized paths, expected denials, no inbound exposure and observed consumer/edge timing. | Pending execution |
| DEI-64 AC-03 | GKE API and approved fixture data | Run the three development fixtures via the planned integral RAG probe, count reevaluations and verify the public record and the citation. | Codex execution operator with the authorized environment | Pending execution | GKE integral RAG run. Retain three case receipts and prove the approved source has the cited record. | Pending execution |
| DEI-64 AC-04 | GKE and authorized on-premise connector | Follow the controlled connector fault and app rollback drills, then repeat the versioned smoke against `/predict`. | Codex execution operator with the authorized environment | Pending execution | GKE outage and rollback drill. Keep the database and approved shared resources intact and record the post-recovery query. | Pending execution |
| DEI-12 AC-02 | GKE Prometheus | Inspect the Prometheus target API and query expected protected gateway series using the monitoring identity. | Codex execution operator with the authorized environment | Pending execution | GKE Prometheus target and metrics identity check. Record target health and representative metric names, plus the expected credential separation. | Pending execution |
| DEI-12 AC-03 | GKE Prometheus and alert rules | Run each controlled fixture and query the alert rule states until firing and resolved are both observed. | Codex execution operator with the authorized environment | Pending execution | GKE alert exercise. Observe firing and resolved states for each rule. | Pending execution |
| DEI-12 AC-04 | GKE Grafana backed by Loki and Prometheus | Send an authorized development request. Use its ID in Grafana to open the ordered Loki events, inspect the duration field and navigate to the linked Prometheus panels. | Codex execution operator with the authorized environment | Pending execution | Prove live correlation for one known request and a matching service/outcome/time window, with sanitized logs and bounded labels. | Pending execution |
| DEI-67 AC-02 | GKE KEDA/HPA | Send controlled in-flight load and read API replica counts and scaler events before, during and after the configured window. | Codex execution operator with the authorized environment | Pending execution | GKE KEDA response check. Record initial, ramp and settling observations plus fixed gateway settings. | Pending execution |
| DEI-14 AC-02 | GKE k6 job and RTX 5090 gateway | Run the versioned 12-cell k6 job and per-cell receipts. Read replica and admission/queue state separately, and restore KEDA values. | Codex execution operator with the authorized environment | Pending execution | GKE matrix run. Collect twelve per-cell receipts, symptoms by component and post-run restoration. | Pending execution |
| DEI-9 AC-03 | Restricted development scoring runner | Run the registered blinded pilot twice more at most through the two isolated judge contexts. Compute kappa from the retained ordinal scores. | Codex execution operator with the authorized environment | Pending execution | Development judge pilot. Capture independent context/identity attestations, round count, both score sets and kappa before freezing. | Pending execution |
| DEI-9 AC-04 | GKE and restricted final evaluator | Run the frozen runner for the four cells and the separate scoring contexts. Record alias/revision/digest for both GPU profiles and invalidation outcomes. | Codex execution operator with the authorized environment | Pending execution | Authorized final GKE matrix and masked scoring. Preserve each cell identity, independent score sets and honest invalidation/absence records. | Pending execution |
| DEI-9 AC-05 | GKE evaluation and the versioned Cloud Storage bucket | Run the planned writer using Workload Identity; independently read the manifest and approved objects. Verify allowed keys, content filters, generations and checksums. | Codex execution operator with the authorized environment | Pending execution | Preserve versioned configurations, sanitized evaluation results and each cell's metadata. A retry preserves earlier artifacts. No secrets or final query text are discoverable. | Pending execution |

## Execution evidence and handoff

- Use existing course regression targets where applicable, including `make tf-fmt`, `make tf-validate`, `make helm-lint` and `make helm-template` from the verified shell. Terraform provider initialization may need network and the approved local toolchain. Local syntax checks do not establish provider acceptance. Record exact tool versions and selected checks.
- Before every push to public UNLu, inspect the complete outgoing diff and commits, as well as selected CI logs/artifacts and any linked evidence. The DEI-69 checklist covers credentials, IP addresses, private paths, raw request bodies and sealed final queries. Record the method and pass/fail locally, stop publication on a finding and use sanitized development fixtures in runner artifacts. Apply the same check to the first push that enables CI.
- Record each member in the anchor CHANGELOG and STATUS with its qualified ACs, unchanged test identity or named method, UTC, actual observer, exit, revision/digest and evidence location under `docs/sdd/changes/DEI-6/evidence/<member>/` when produced. Record failing attempts as such. Sanitize provider records, question bodies, file paths and credential materials before storing any evidence in Git.
- Keep the DEI-36 final corpus questions restricted through porting and calibration. Evaluate from GKE with assigned read-only snapshots, no CKAN augmentation and the agreed protocol. Load testing uses development data in a separate controlled run. Treat DEI-63 timings and historical GPU benchmarks as distinct evidence sources.
- During runtime, stop the affected step on missing authorization, a broken dependency, scope mismatch, unsafe route/identity, wrong corpus or image, invalid measurement, failed restore, stale evidence or resource limit breach. Restore the approved configuration and retain the outcome. Never replace missing real evidence with a smoke against the stub. DEI-70 closes evidence collection with an attributable report and verified cleanup of temporary assets under the approved scope.
- Spawn fresh independent QA and code-review agents under Alexandria's read-only, separate-context protocol after all 14 members reach local validation. QA and CR verify the same current revision using distinct role inputs. Resolve findings and retain evidence and approval for the fresh head. Preserve human merge and separately authorized post-merge Jira closure.

## Approval and delivery delegation

Approval requested for the exact 14 SPEC files and this PLAN. Proposed execution owner is Codex in the UNLu workspace. Proposed branch `feat/DEI-6-unlu-cdke-cloud-train` branches from the verified UNLu `main`. Within approval, create/check out that named branch, stage only train-owned files, make signed Conventional Commits if required by local policy, run authorized local/runner checks, push the named branch to the public UNLu origin after each approved pre-push evidence check, including an initial CI-only validation push when DEI-69 is ready, and prepare and update one PR against `main` after the independent gates. Preserve the existing local `AGENTS.md` edit and the course examples.

Provider spending/provisioning, DNS/Access publication or mutation, Jira status/sprint writes, and closure are separate approvals. Katherine performs the merge. No force-push, branch deletion, history rewrite, or copying local volume, credentials, raw final queries or model weights is included. A changed decision, dependency that alters observable behavior, or acceptance criterion returns to the affected approval gate.
