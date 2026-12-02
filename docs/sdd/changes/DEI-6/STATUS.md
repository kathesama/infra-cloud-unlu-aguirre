# DEI-6 planning status

Phase: Consolidated QA and code review passed. The 14-member train is ready for a single PR handoff.

## Train snapshot

| Order | Member | Jira observed | AC evidence | Next gate |
|---|---|---|---|---|
| 1 | [DEI-71](../DEI-71/SPEC.md) | To Do | 3 ACs covered by local inventory and custody review | Consolidated train QA and CR |
| 2 | [DEI-68](../DEI-68/SPEC.md) | To Do | 4 ACs covered by approved provisioning, live identities, Access rotation and storage evidence | Candidate GitHub OIDC exchange at the later CI and integration gates |
| 3 | [DEI-65](../DEI-65/SPEC.md) | To Do | 3 ACs covered by GKE StatefulSet, isolated restore and local replay checks | Consolidated train QA and CR |
| 4 | [DEI-7](../DEI-7/SPEC.md) | To Do | 3 ACs covered by provenance, immutable corpus replay and bounded enrichment checks | Consolidated train QA and CR |
| 5 | [DEI-66](../DEI-66/SPEC.md) | To Do | 3 ACs covered by the pinned CPU image, GKE indexes and measured sizing | Consolidated train QA and CR |
| 6 | [DEI-8](../DEI-8/SPEC.md) | To Do | 3 ACs covered by live retrieval, replayed development calibration and dual-tokenizer context checks | Consolidated train QA and CR |
| 7 | [DEI-6](../DEI-6/SPEC.md) | To Do | AC-01 through AC-03 covered. Amended AC-04 passed local PostgreSQL and contract validation. | Independent QA and code review |
| 8 | [DEI-69](../DEI-69/SPEC.md) | To Do | Candidate hosted CI, publication review, and k3s rollout/rollback verified | Consolidated review and default-branch dispatch after merge |
| 9 | [DEI-64](../DEI-64/SPEC.md) | To Do | All four ACs covered. AC-03 includes a cited answer, abstention and the separately approved GKE enrichment replay with the sealed CKAN snapshot. Live CKAN remains an observed limitation. | Consolidated train QA and CR |
| 10 | [DEI-12](../DEI-12/SPEC.md) | To Do | All four ACs covered, including protected Prometheus scrape, alert firing and recovery, and Grafana log-to-metric correlation | Consolidated train QA and CR |
| 11 | [DEI-67](../DEI-67/SPEC.md) | To Do | AC-01 and AC-02 covered. KEDA scaled the API from one to three ready replicas and back to one with the gateway profile fixed. | Consolidated train QA and CR |
| 12 | [DEI-14](../DEI-14/SPEC.md) | To Do | AC-01 and AC-02 covered. All twelve cells measured, with 126 cited successes of 162 and restored KEDA. | Consolidated train QA and CR |
| 13 | [DEI-9](../DEI-9/SPEC.md) | To Do | All five ACs covered. Four valid cells, 97 paired responses, kappa 1.00, verified immutable archive and Qwen restoration. | Consolidated train QA and CR |
| 14 | [DEI-70](../DEI-70/SPEC.md) | To Do | AC-01 through AC-03 covered by the final report and named evidence review. | Consolidated train QA and CR |

## Authority and prerequisites

- Draft target is UNLu only. Preserve the existing `AGENTS.md` edit and course content. Keep the final set sealed.
- Katherine approved the exact revised bundle in the task conversation. The branch and local execution are active under the delegated delivery scope. The provider cost and scope authorization gates billable or live changes. Jira transitions and human merge remain separate.
- The current Windows PATH check did not find Helm, k3d, Terraform/OpenTofu or gcloud. WSL discovery was denied in the current sandbox. Verify the actual execution runner before GKE work. No member runtime evidence, candidate CI result or independent verdict exists for this draft. The observed course CI run is baseline evidence.
- Jira returned no open-sprint membership for these issues at planning time. Check the applicable project profile before any active Jira admission. This draft made no issue, status, sprint or board changes.

## Draft validation and approval identity

- `alisd validate workspace --repo . --ticket DEI-6` and `alisd validate changelog --repo . --ticket DEI-6 --base d1a57abe85d3c16d4ef43d82c3a48adc9cfe6f85` reported clear.
- `alisd validate spec-plan --repo . --ticket DEI-6` returned `CATALOG_UNAVAILABLE` (exit 2). This executable looks for a source-tree catalog at `content/rules/engineering/README.md`. UNLu's installed catalog lives under `.alisd/rules/engineering/`.
- Revised plan structure checked against the current installed catalog. 14 SPECs, 47 qualified ACs, 21 pending runtime checks, 21 Jira subtasks, and 14 engineering packs. The existing `AGENTS.md` bytes and empty index were verified.
- Approval bundle SHA-256: `5d1c0bcf3fe3e015ba30c8eb839662f6d6feceafb0c2dd33504079fb421e54ef`. Use the SHA-256 of the UTF-8 list of `<file SHA-256><two spaces><repository-relative POSIX path><LF>` lines for all 14 SPECs and the anchor PLAN in sorted path order.

## Hosted CI baseline

GitHub confirmed public visibility. The explicit `ci.yml` dispatch returned HTTP 422 because the default-branch workflow has no manual trigger. No runner was requested by that attempt. [The latest observed push run](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/45745797515) completed both test, both build and both OIDC publish jobs. The new manual trigger, candidate CI and real GKE deployment remain pending execution.

## DEI-71 local handoff

Inventory and publication/custody review: [DEI-71 RAG port inventory](../../../architecture/cdke-port-inventory.md). DEI-62 and DEI-63 were rechecked Done. DEI-36 remains Done. DEI-71 and DEI-68 remain To Do in Jira. No execution lifecycle profile was configured locally and the PLAN leaves tracker writes separately scoped.

## DEI-68 local preflight

[Candidate scope and estimate](../../../operations/cdke-cloud-runbook.md) proposes an isolated 24-hour GKE run at approximately USD 15.06 before credits, with a proposed USD 25 operational envelope. This estimate uses bounded sizes and allowances. Actual project, quota, workload sizing and billing are gated by the authenticated preview.

Terraform 1.16.5 in a temporary Docker context passed the formatting check. In a separate transient directory, the signed HashiCorp Google provider 6.40.0 initialized with the backend disabled and the configuration validated. A mock provider plan passed five scope assertions. A temporary change disabling private nodes failed the expected assertion. These checks cover design and syntax. Authenticated infrastructure and runtime evidence remain pending.

The first local preflight preceded ADC setup. See the authenticated review below for the current validation and provider prerequisites.

## DEI-68 authenticated review

The [authenticated preflight receipt](evidence/DEI-68/authenticated-preflight.md) records 25 creates, zero updates and zero deletes against the empty CDKE state baseline. The candidate used an isolated local backend. Re-read the GCS prefix after the preview and confirmed it was still empty. Secret Manager was disabled, and existing deploy trust needs the scoped workflow and ref/environment guard. The proposed scope remains a 24-hour window with a USD 15.06 estimate and USD 25 operational envelope. Secret Manager activation and the scoped OIDC binding were separately authorized and verified.

## DEI-68 authorized provisioning

The [provisioning and read-back receipt](evidence/DEI-68/authenticated-preflight.md#authorized-gcs-initialization-and-provisioning) records Katherine's 24-hour authorization and the matching native GCS plan applied on 2026-12-01. An initial apply and a scoped IAM recovery added all 25 approved resources in total, with zero updates and zero deletions. The remote state and provider metadata verified the running private-node GKE environment, Artifact Registry, versioned evidence bucket and five empty secret containers. Both nodes were Ready in the Kubernetes API.

DEI-68 passed its local evidence gate. AC-01 has approved scope and cost evidence. AC-02 has live from-pod workload identity and outbound HTTPS evidence, plus the scoped deployer trust read-back. Record the actual candidate GitHub OIDC exchange at the later workflow and integration gates. AC-03 has the live Access rotation and revoked-token denials. AC-04 has live versioned bucket and access-boundary checks. [GKE permissions](evidence/DEI-68/authenticated-preflight.md#live-gke-workload-identity-and-storage-fixtures) and [Cloudflare rotation and cleanup](evidence/DEI-68/authenticated-preflight.md#accepted-cloudflare-access-rotation-and-teardown-from-gke).

The authorized GKE window ends at 09:57:23 Buenos Aires on 2 December 2026. The estimate is USD 15.06 before credits, with a USD 25 operational envelope. No automatic shutdown is configured.

Terraform reconciliation passed with no changes proposed against all 25 live resources. The graph orders Workload Identity IAM bindings after cluster creation. The provider compatibility rule is limited to the derived legacy endpoint attribute. See the [read-only reconciliation result](evidence/DEI-68/authenticated-preflight.md#terraform-reconciliation-after-provisioning).

## DEI-65 PostgreSQL persistence verified

The [live PostgreSQL receipt](evidence/DEI-65/postgres-gke.md) covers AC-01 and AC-02 on GKE. The original screenshot was captured before teardown and remains outside the public repository. The source StatefulSet and its 10 GiB PVC remain available. The isolated restore release, disk and namespace are gone, along with the synthetic rows and local dump. AC-03 remains covered by the [local replay check](evidence/DEI-65/postgres-local.md).

## DEI-7 corpus verified

The [DEI-7 receipt](evidence/DEI-7/ckan-corpus.md) records the verified 1,293-record CKAN source snapshot, 667 v0 chunks, 2,659 v1 chunks and the repeatable enrichment checks. The approved manifests bind the archived source and development input. Both output versions await the E5 GKE index build in DEI-66. Raw inputs and outputs remain in private custody.

## DEI-66 E5 and GKE indexes verified

The [E5 runtime evidence](evidence/DEI-66/e5-gke.md) verifies the internal CPU Deployment, both pinned corpus versions and two development samples. GKE retains the verified v0/v1 indexes and E5. The original capture remains in private custody and both temporary index Jobs and Secrets were removed. The accepted Helm configuration uses a 1,280 MiB memory request and a 2 GiB limit. DEI-8 follows with the available E5 query and PostgreSQL retrieval inputs.

## DEI-8 retrieval and context verified

The [DEI-8 development receipt](evidence/DEI-8/retrieval-development.md) records the identical read-only GKE replays, the 0.852 threshold, 16 correct v1 acceptances, eight v1 abstentions and the expected v0 evidence limitation. Both pinned chat templates fit the shared cited record and output reserve. The next member is DEI-6 orchestration.

## DEI-69 CI and local Kubernetes verified

[Hosted CI and k3s evidence](evidence/DEI-69/ci-and-k3s.md) records a successful feature-branch CI run with all expected coursework jobs, the CDKE regression and smoke, a cited query before and after Helm rollback, and verified cleanup. The rehearsed code and images are ready for the separately scoped DEI-64 runtime.

## DEI-64 integration and remaining gate

[Rollout observations](evidence/DEI-64/rollout.md) record the OIDC deployment, protected GKE-to-RTX 5090 path, rejection of both retired Access credentials, a 54.925-second observed queue margin, and controlled tunnel and Helm recovery. The application remains internal. Live CKAN returned no usable result across the 16 answerable development records and bounded retries. The approved sealed-snapshot replay exercised the deployed code with live PostgreSQL, E5 and generation. It resolved the gap, updated one delta embedding, ran one reevaluation and returned a verified citation. All three RAG receipts are available.

## DEI-12 observability verified

The [GKE observability receipt](evidence/DEI-12/observability.md) covers the
protected gateway scrape, API measurements, three alert transitions and
Grafana correlation for a cited development request. DEI-67 can use the
per-target API in-flight series from the verified Prometheus service.

## DEI-67 KEDA verified

The [autoscaling receipt](evidence/DEI-67/autoscaling.md) records the
absolute in-flight Prometheus trigger, live HPA events, ready API replica
expansion and contraction, and the unchanged on-premises capacity.

## DEI-14 fixed capacity verified

The [capacity receipt](evidence/DEI-14/fixed-capacity.md) records the complete
matrix and distinguishes six API and 30 gateway rejections from the 126
successful responses. The GKE deployment returned to the original KEDA
profile and the temporary fixture objects were gone before admitting DEI-9.

## DEI-9 final evaluation verified

The [evaluation receipt](evidence/DEI-9/evaluation.md) records the four
valid runs, all 97 blinded response pairs, three typed model-output
failures, separate retrieval and generation metrics, and six GCS
generations verified by distinct identities. The original Qwen gateway
profile and protected route were restored.

## DEI-70 final report

The [final report](../../../reports/cdke-final-report.md) binds the four
integration cases, live infrastructure receipts, capacity matrix, cost
estimate and the immutable evaluation archive. All 14 member-level
evidence gates are covered. The delivery gate requires the consolidated
independent QA and CR receipts and the single PR.

## Consolidated review corrections

The first independent [QA](QA.md) and [code review](REVIEW.md) found
delivery defects after the member checks. The signed fixes enforce sealed
inputs, keep the timed request and its transaction bounded, persist
genuine CKAN evidence gaps during lookup failure, reject malformed E5
responses and unexpected gateway origins, and separate database privileges.
The four historical evaluation cells and their original archive are unchanged.
Independent follow-up and the consolidated PR remain the delivery gate.

## Pre-amendment handoff assessment

The [exact candidate CI](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46798010940) passed
51 tests plus the packaged API, Helm and classroom checks. The
[OIDC rollout](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46798127532) of
`79e755354818425a3fb2b06fd77f05d769180580` succeeded. A GKE development query returned
HTTP 200 with its expected citation and a durable request event in
2.532 seconds. The four original final evaluation
cells and their archive retain their original measurement identity.

The real PostgreSQL regression rejects a delayed commit submitted
after expiry. Independent QA and code review identified a different
ordering under DEI-6 AC-04. PostgreSQL may admit a commit before the
cutoff, while durability or acknowledgement remains unresolved when
FastAPI returns its infrastructure response. [Code review](REVIEW.md)
retains P8. The latest QA assessment retains P3 and requires the
maintainer's decision on the intended consumer contract. The QA
report file remains at the last complete artifact because automatic
review rejected the replacement report write. The approved SPEC and
PLAN retain their original bytes. PR handoff awaits resolution of
this finding. Jira read-back showed all 14 members in To Do.

## Approved timeout amendment

Katherine approved the exact DEI-6 SPEC and common PLAN diff on
2 December 2026. The approved Windows patch produced the bundle
c098dfe10ec3ebe657580aed66333e352abf69c642b88bfb93029748001cbc95.
The canonical Git bundle is
e4f6404512e4aafc22e1ead71170f599cb34bc6e30ac2d1a2dc5fa40a3b443ad.
Only the two approved files changed line endings from the applied
Windows representation to LF. Their normalized content is identical.
Amended AC-04 passed local and hosted validation and the independent closing review.
The previous review and execution records remain historical receipts.

## Consolidated closing verdict

The independent QA and code review at d2073b2761440f826774d4f7537e0ac420148577 passed the single-PR
handoff. QA recorded 47 of 47 criteria covered at this gate. The [exact
hosted run](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46902960430) passed 57 CDKE tests, the API image contract smoke, chart
validation and all four coursework jobs. The current candidate has the
approved synchronous 60-second deadline and a 250 ms persistence reserve
measured on the local PostgreSQL fixture. The latest runtime evidence in
GKE applies to the earlier authorized image. The [academic
report](../../../reports/cdke-final-report.md) retains the original
runtime and evaluation measurements.

The remaining default-branch validation-only dispatch is a documented
post-integration task under DEI-69. Jira read-back found all 14 members
in To Do. Tracker writes and merge are separately controlled.
