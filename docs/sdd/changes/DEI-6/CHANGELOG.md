# DEI-6 changelog

## 2026-11-30T22:50:46Z | Initialize the UNLu cloud planning package

- Read UNLu instructions, the installed Alexandria planning skills and consumer validator contract. Observed the repository baseline at `d1a57abe85d3c16d4ef43d82c3a48adc9cfe6f85` with an empty index and a pre-existing edited `AGENTS.md`.
- Observed 14 To Do Jira train members and 21 direct subtasks. Verified no cloud member in an open sprint. DEI-27 and DEI-36 remain Done historical inputs. DEI-62 and DEI-63 were Done.
- Confirmed the pinned archive commit, DEI-36 seal blob and DEI-63 Bruno collection object exist locally. The final questions stayed sealed.
- Prepared one member SPEC per story and one PLAN anchored at DEI-6, with DEI-71 first and DEI-70 last. Resolved the prior planning draft's GKE/stub overlap by using the delivered DEI-63 evidence and assigning live cloud validation to DEI-64.
- `alisd validate workspace --repo . --ticket DEI-6` reported clear. The CLI update could not stage beside the executable in the sandbox. A reinstall declined the existing tracked edit. Continued with the verified installed payload.

## 2026-11-30T22:53:20Z | Verify the UNLu draft

- Observed clear workspace and initial changelog validation. The installed SPEC/PLAN CLI validator was blocked by `CATALOG_UNAVAILABLE`. A separate read-only check passed on the actual 14 SPECs, 43 ACs, 17 runtime rows, 21 Jira subtasks, 14 catalog rows and the 18 file/link/format checks.
- Verified the exact approval bundle `f3ba89025cf57ecd43d3bdfe33cf1697bebbb023410718bcee716927a78b8738`, retained the unrelated `AGENTS.md` bytes and kept the index empty.

## 2026-11-30T23:17:16Z | Align the draft with the approved cloud proposal

- Confirmed public GitHub visibility. Attempted `ci.yml` manual dispatch on `main` and observed HTTP 422 for the missing trigger. Read back test, build and OIDC publish successes from [push run 45745797515](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/45745797515).
- Revised DEI-69 and DEI-68 for hosted CI, gated Terraform/Helm OIDC deployment, k3s validation, the public evidence check and the private versioned bucket. Moved DEI-69 ahead of DEI-64 for the k3s and CI gates.
- Added Grafana/Loki/Alloy correlation to DEI-12 and versioned storage receipts to DEI-9. DEI-70 now identifies the exact DEI-64 cases and the bucket costs and evidence.
- Revised plan structure checked against the current installed catalog. 14 SPECs, 47 qualified ACs, 21 pending runtime checks, 21 Jira subtasks, and 14 engineering packs. Checked revised approval bundle `5d1c0bcf3fe3e015ba30c8eb839662f6d6feceafb0c2dd33504079fb421e54ef`.

## 2026-11-30T23:25:44Z | Approve the bundle and verify the DEI-71 port inventory

- Katherine approved revised bundle `5d1c0bcf3fe3e015ba30c8eb839662f6d6feceafb0c2dd33504079fb421e54ef` in the task conversation and resumed work on the verified UNLu train branch. Recomputed the frozen PLAN/SPEC bundle and confirmed the pre-existing AGENTS.md bytes.
- DEI-71 AC-01 and AC-02. Verified 252 extraction references against the archived Git tree. Wrote a map for 82 cloud candidates with owner, destination and publication review flags. The local Python/Git inventory check exited zero and source bodies stayed in CDKE.
- DEI-71 AC-03. Validated the three non-final sealed input digests, counted 24 development records and used the manifest and Git blob identity for the final set. Recorded a hash-only check and restricted custody for DEI-9. The final payload remained unopened.
- Jira read-back observed DEI-56, DEI-62, DEI-63 and DEI-36 Done, with DEI-71 and DEI-68 To Do. The approved PLAN delegates local implementation and delivery, with tracker writes and provider actions separate.


## 2026-11-30T23:33:11Z | Prepare and verify DEI-68 local provider candidate

- Prepared a dedicated Terraform root for the zonal private-node cluster, controlled outbound NAT, separate IAM, artifact registry and private versioned bucket. Preserved the existing classroom state and modules.
- DEI-68 AC-01 is Partial. Attached the cost assumptions, a 24-hour operating window and proposed USD 25 envelope. The authenticated project preview and approval are outstanding.
- Planning verification used Terraform 1.16.5 and the HashiCorp-signed Google 6.40.0 provider. Observed zero exit from terraform fmt -check, init without backend and validate, plus one passing simulated provider plan with five scope assertions. A negative private-node control failed the expected assertion in the scratch copy.
- DEI-68 AC-02 to AC-04 remain Not Covered. Local credential discovery found no ADC; no provider calls or apply ran. Jira observed To Do and was left under its separate authority.
- Candidate SHA-256:
  - d1ee22caf2760aaa24cc94fc1caa51383a53018d134b34324dd557beab13b2b5  terraform/envs/cdke-dev/main.tf
  - 9dee8de96abcfdf25cee37647904fe8d6e209a90181138bd1b255bab57c6a262  terraform/envs/cdke-dev/variables.tf
  - a3877fc3b7ce77af345990f69527848a19b302acdd0dd547ba8d01bad6e99faf  terraform/envs/cdke-dev/outputs.tf
  - 8e995eaa888b82f50f3c97a60d0e3653da4c70d45ea0edc35ce0790b490cab42  docs/operations/cdke-cloud-runbook.md

## 2026-12-01T12:41:03Z | Verify the authenticated DEI-68 Terraform candidate

- Used the isolated Google ADC for reads of the configured project, GKE, billing, quotas, IAM trust, Secret Manager metadata, networks and GCS state metadata. Confirmed an active billing link, available capacity, zero clusters, an empty CDKE prefix and three non-overlapping proposed ranges.
- Recorded the real Terraform 1.16.5 preview and exact state isolation method. Detailed exit 2 listed 25 creates and zero updates or deletes. Read-back found the GCS prefix still empty. AC-01 scope, estimate and gate evidence are linked from STATUS.
- Secret Manager returned SERVICE_DISABLED. The current GitHub deployment binding is repository-scoped, and the returned configuration provides no ref or environment guard. Its registry publisher and deployer are separate. Recorded prerequisites for provider authorization and live ACs. No provider mutation or apply ran.

## 2026-12-01T12:50:48Z | Verify DEI-68 Secret Manager and scoped OIDC readiness

- Used the separately granted authorization to enable the verified Secret Manager API and update only the GitHub provider attribute map and the deployer's federated member. Read back the enabled API and five absent credential containers.
- Read back the scoped deployer member, other unchanged deployer bindings, preserved provider fields and independent registry publisher policy. CEL Go verified four expected allow cases and eight expected deny cases. Live GitHub exchange remains a runtime check.
- Refreshed the authenticated Terraform review after both changes. Verified 25 identical adds and no updates or deletes. Read back the GCS prefix as empty. Approval for initialization of the empty GCS state and provision remains separate.

## 2026-12-01T13:15:04Z | Provision and verify the authorized DEI-68 infrastructure

- Initialized only the dedicated GCS state prefix and verified the regenerated native plan against the approved 25 additions. The first apply added 18 resources. Seven IAM grants were rejected while the GKE Workload Identity pool did not exist. A targeted recovery verified and added only those seven grants after GKE was running. The remote state listed exactly the 25 reviewed addresses, with zero applied updates and zero deletions.
- An unrestricted recovery preview proposed changing the legacy GKE private endpoint attribute. Only the seven IAM creates were applied. DNS-only control-plane access was verified.
- Confirmed running GKE and CPU pool in us-central1-a, two Ready private nodes, DNS-only control plane, Workload Identity Federation, one NAT egress address, a Docker registry and five empty secret containers.
- Read back enforced bucket privacy, uniform IAM, versioning and separate writer and reader principals. AC-02 through AC-04 runtime checks are outstanding. Jira was left under its separate authority.
- Recorded the 24-hour authorization ending at 09:57:23 Buenos Aires on 2 December 2026 in the [public provisioning receipt](evidence/DEI-68/authenticated-preflight.md#authorized-gcs-initialization-and-provisioning). Verified the approved SPEC and PLAN bundle before recording the result.

## 2026-12-01T13:45:55Z | Reconcile DEI-68 Terraform ordering and legacy endpoint state

- RED: Terraform 1.16.5 graph check from the original root exited 1 because neither workload IAM binding depended on the GKE cluster. An unrestricted provider-backed read-only plan returned detailed exit 2 for the derived legacy endpoint attribute.
- GREEN: The same assertions passed after ordering the IAM resources behind cluster creation. Isolated format and provider schema validation passed. The fresh read-only plan returned detailed exit 0, retained all 25 resources and kept the DNS endpoint enabled, IP endpoints disabled and nodes private.
- Kept deployed resources read-only, and preserved the approved SPEC and PLAN. DEI-68 runtime matrix still needs separately scoped fixture and Access operations.

## 2026-12-01T15:01:26Z | Verify DEI-68 workload identity and Cloud Storage from GKE

- Katherine authorized the isolated runtime fixtures and a temporary Cloudflare Access test. Four private-cluster pods under separate Workload Identity accounts ran 27 permission and integrity checks. Observed seven expected HTTP 200 responses and 20 expected HTTP 403 denials. This covers live Secret Manager separation for AC-02 and the bucket permissions for AC-04.
- Verified cleanup of both namespaces, five synthetic secret versions and one fixture object generation. The bucket's standard seven-day soft-delete policy retains the deleted synthetic file temporarily. Kept the existing Terraform resources and public planning bundle.
- AC-02 Cloudflare HTTPS and AC-03 Access rotation remain pending. The temporary spike hostname was withdrawn after DEI-63, and an active scoped operator token was unavailable. The OIDC candidate workflow exchange remains a later CI and integration observation.

## 2026-12-01T17:35:05Z | Diagnose DEI-68 Cloudflare edge rejection

- Published only the temporary synthetic Cloudflare route with distinct Access apps, service token policies and matching connector audiences. Both credentialed GKE requests reached Cloudflare and returned HTTP 403 with CF-Ray. The Cloudflare Security Events rows for inference and monitoring attributed both rejects to Browser Integrity Check. The overall fixture exited 1.
- Verified full scoped cleanup. Staged a narrow option for human review in the Cloudflare dashboard. No configuration rule was applied during the diagnostic run. AC-02 outbound edge evidence is partial and AC-03 rotation is pending.

## 2026-12-01T17:52:40Z | Verify the next Cloudflare edge control and clean up

- Applied the approved temporary Browser Integrity Check rule only to the synthetic hostname, fixture paths and client. Observed two HTTP 403 challenge responses from GKE. The matching Cloudflare events reported Security level, Managed Challenge, rule iuam.
- Verified all temporary runtime resources removed and disabled the scoped rule in the browser. Prepared the same rule with the additional setting for action-time review. Verified the probe locally with four full simulated cases and three failure controls. This local validation does not substitute for the two pending live ACs.

## 2026-12-01T17:58:44Z | Verify DEI-68 Cloudflare egress and Access rotation

- Under the two narrowly scoped, authorized Cloudflare settings, four GKE pods ran 16 HTTPS checks with validated TLS and a Ray header. All ten allowed and six rejected requests matched the expected status and the synthetic origin events. Confirmed both replacement identities succeeded before revoking the old pair, and both old identities were absent from provider inventory and rejected after revocation.
- Verified cleanup of DNS, Tunnel, two Access applications, four credentials, both namespaces, nine test secret versions and the disposable Docker stack. The temporary configuration rule was removed in the dashboard and the three pre-existing active rules remained.
- DEI-68 local evidence gate completed. The GitHub candidate exchange and the real gateway rollout keep their later runtime gates. DEI-65 is the next member. No tracker transition occurred.

## 2026-12-01T18:06:16Z | Prepare and verify DEI-65 PostgreSQL locally

- Ran the targeted AC-03 test before implementation and observed the intended missing schema failure. Ported both original migrations byte for byte. The same test then passed with unchanged input, including repeat application and a version-isolated fixture rebuild.
- Added the internal PostgreSQL StatefulSet chart with a retained 10 GiB standard-rwo claim on GKE and a 2 GiB local-path overlay for k3s. Helm 3.19.0 lint and rendering passed for all five repository charts and both profiles. Verified the pinned database boot and extension under the chart hardening settings in a network-isolated Docker fixture.
- Documented the GKE persistence, backup and source-alias guard. AC-01 and AC-02 retain their live proof requirements. No GKE PostgreSQL resource, storage claim or runtime secret was applied during local verification.

## 2026-12-01T18:41:40Z | Verify DEI-65 PostgreSQL persistence and restore on GKE

- DEI-65 AC-01. Observed the internal ClusterIP service, one Ready StatefulSet replica, the retained 10 GiB standard-rwo CSI claim, both migrations and pgvector 0.8.7 on the authorized cluster.
- DEI-65 AC-02. Replaced the primary pod and observed the unchanged PVC, PV and fixture digest. Restored the private synthetic archive to a separately initialized release after rejecting the source as a restore target. Both versions, counts and fixture digests matched and the source was unchanged.
- Captured the original live view. Verified deletion of the temporary restore namespace, disk and local dump, then checked the retained primary and zero remaining fixture rows. The [live receipt](evidence/DEI-65/postgres-gke.md) records evidence identities.
- DEI-65 AC-03 retains its local RED and GREEN replay proof. The local evidence gate passed. No Jira transition occurred.

## 2026-12-01T18:52:14Z | Complete local DEI-7 corpus and enrichment verification

- DEI-7 AC-01. Verified the retained CKAN manifest and 1,293 records against their hashes and provenance. Recorded the license filter and source boundaries in the source inventory.
- DEI-7 AC-02. Rebuilt and replayed immutable v0 and v1 in private storage. Both index hashes and counts matched the draft-approved archive. Ambiguous manifest identity and content drift were rejected without changing a frozen version.
- DEI-7 AC-03. Verified authoritative absence, infrastructure failure, final-mode rejection and replay. An isolated PostgreSQL exercise proved transactional single-row lineage under concurrent requests. Removed that fixture database and the temporary development input copy.
- All six CDKE local regressions and the scoped lint check passed. See the [CKAN corpus receipt](evidence/DEI-7/ckan-corpus.md). Retained the exact approved SPEC/PLAN identities. The qualified local gate passed and DEI-66 owns live E5 and indexing. No Jira transition occurred.

## 2026-12-01T19:18:51Z | Build and verify the DEI-66 CPU E5 and index candidate locally

- DEI-66 AC-01. Observed the archived prefix and pin failures followed by eight passes on the identical focused test file. Built and validated the offline non-root CPU image against all pinned model artifacts. Helm lint and both index Job variants rendered successfully.
- DEI-66 AC-02 and AC-03. Reproduced both corpus counts with real E5, exercised PostgreSQL replay and captured a local synthetic smoke measurement. See the [local receipt](evidence/DEI-66/e5-local.md). GKE index and sizing evidence are pending.

## 2026-12-01T19:39:28Z | Verify DEI-66 indexes and E5 sizing on GKE

- DEI-66 AC-01 and AC-02. Deployed the pinned internal E5 CPU image in the existing GKE cluster and verified both sealed index Jobs. The PostgreSQL pod and PVC were preserved. Observed 667 v0 and 2,659 v1 vector and lexical rows. The earlier withdrawn generation link remained absent during query and index checks.
- DEI-66 AC-03. Recorded two warm sets of 24 development queries and measured service RSS and container memory. Set the E5 memory request to 1,280 MiB, retained the 2 GiB limit and verified the new deployment and preserved index counts.
- Archived the original live capture in private custody and verified both temporary Jobs and their payload Secrets were removed. The [GKE evidence](evidence/DEI-66/e5-gke.md) records observations and the sizing decision. DEI-66 passed the local evidence gate. No Jira transition occurred.

## 2026-12-01T19:52:08Z | Verify DEI-8 hybrid retrieval and shared evidence budget

- DEI-8 AC-01. Ported version-scoped PostgreSQL vector and Spanish full-text search with deterministic RRF and record provenance checks. Observed repeatable live results from both search signals in each version.
- DEI-8 AC-02. The two read-only development calibrations reproduced the identical policy at 0.852. v1 accepted the correct structured evidence for 16 cases and abstained on eight. v0 abstained on 24. Technical retrieval errors have their own exception path. The final split stayed sealed.
- DEI-8 AC-03. Validated both pinned chat templates against each of the 16 accepted cited prompts with the shared 192-token output reserve. Verified typed overflow behavior. Archived the [development receipt](evidence/DEI-8/retrieval-development.md).
- The unchanged focused tests passed after the archive red. The complete regression suite passed 20 tests, and Ruff passed. DEI-8 passed local validation with the Jira state recorded separately.

## 2026-12-01T20:07:16Z | Verify the local DEI-6 orchestration candidate

- Added the dedicated FastAPI/OpenAPI contract, pinned generation transport and transaction-bounded retrieval, enrichment, indexing and one reevaluation.
- Verified typed capacity, context and infrastructure handling, correlation and citation validation. The database fixture proved the absence of new knowledge-gap state after a generation outage and the read-only frozen boundary.
- The focused tests, complete 28-test regression and Ruff passed. See the [orchestration evidence](evidence/DEI-6/orchestration.md). DEI-69 takes the next execution slot.

## 2026-12-01T20:23:35Z | Verify DEI-69 hosted CI and isolated k3s rollback

- Validated all local CDKE tests and both pinned tokenizer templates in the Linux image. Published only the reviewed candidate branch for validation. The actual hosted CDKE job and all existing coursework test and build jobs passed.
- Verified hygiene of all 18 outgoing commits and inspected the hosted log and artifact records. The candidate CI push was credential-free and the cloud deploy job was not run by it.
- The isolated k3s chart obtained a citation with the real local CPU E5 and PostgreSQL and the synthetic generation stub. Helm rollback preserved the PVC and restored the expected API settings and cited response. Removed the test cluster and verified deletion.
- Recorded the [DEI-69 evidence](evidence/DEI-69/ci-and-k3s.md). The GKE application and real Cloudflare route are the DEI-64 execution boundary.

## 2026-12-01 | Prepare the DEI-64 hybrid runtime and diagnose the hosted rollout

- Verified Qwen inference on the RTX 5090 behind the pinned gateway with zero published local ports. Created the protected dedicated tunnel and distinct service identities and recorded five enabled Secret Manager versions without exposing values.
- Hosted CI passed and the authorized GitHub OIDC workflow began. The refresh returned exit 1 under the deploy identity and stopped before Helm. A provider-refresh plan with the platform operator returned exit 0 with no changes. The hosted recheck identified denied Secret Manager and Cloud Storage metadata reads.
- Preserved the Terraform refresh gate and left the hostname unpublished. See the [DEI-64 rollout observations](evidence/DEI-64/rollout.md).


## 2026-12-01 | Verify the DEI-64 hosted rollout and locate the edge challenge

- Applied and read back the separately authorized, time-bound metadata access for Terraform. Full refresh and the Helm rollout passed through the exact GitHub OIDC deployment. Direct Kubernetes read-back verified the application digest and private Service.
- Published the real proxied route after verifying application readiness and separate per-route Access audiences. Confirmed the Cloudflare browser challenge from the authorized GKE caller and local monitoring client. The existing route authentication remains enforced.
- Verified from the deployed API one expected abstention and no durable state for the correlated infrastructure error. See the [DEI-64 rollout observations](evidence/DEI-64/rollout.md).


## 2026-12-01 | Activate the approved Cloudflare header filter and diagnose the remaining challenge

- Deployed and verified the exact host, method, path and header-scoped rule. Both the valid GKE request and its controls still received Cloudflare browser challenges. The matching security event reported iuam.
- Verified the existing single reserved GKE NAT egress address through Google Cloud. The source address remains private and the proposed source-based rule is pending authorization.


## 2026-12-01 | Correct the DEI-64 Cloudflare header-case predicate

- Isolated the cause with two HTTP/1.1 requests from the same GKE pod and corrected only the case comparison in the existing rule. Both header spellings now work with valid credentials. Access and the bearer rejection controls still pass.
- The real gateway health, models and metrics passed. The subsequent generation timeout is recorded separately. See the [DEI-64 rollout observations](evidence/DEI-64/rollout.md#confirmed-header-casing-defect-and-same-scope-correction).


## 2026-12-01 | Verify real cited generation and tunnel recovery in GKE

- Passed the indexed development question with a verified citation after the Cloudflare rule correction. The live CKAN source checks recorded errors, timeouts and unavailable catalog entries for the separate enrichment case.
- Paused and restored the dedicated connector, observed the typed infrastructure error and the circuit breaker, and verified successful cited generation after recovery. The read-only PostgreSQL check confirmed zero failed request events and zero gaps from the outage test.
- The controlled Helm rollout and rollback both returned successful cited responses. The original PostgreSQL PVC stayed bound and the application returned to its reviewed settings.

## 2026-12-01 | Verify DEI-64 credential rotation and queue margin

- DEI-64 AC-01 and AC-04 retain their verified rollout, tunnel interruption and recovery receipts. DEI-64 AC-02 now has live rotation evidence for both scoped Access identities, with old-token HTTP 403, new-token HTTP 200, and verified new versions mounted by GKE. Revoked the two old Access tokens and disabled the four prior Secret Manager versions.
- Four concurrent cited development requests succeeded over the real hybrid path in up to 5.075 seconds. The maximum leaves 54.925 seconds of observed margin. The pinned Bruno replay remains 9/11 and the receipt explains the two independent outcomes.
- DEI-64 AC-03 remains blocked for its third receipt. The indexed and abstention cases passed. All 16 answerable development source lookups from GKE and bounded retries yielded no usable CKAN record for the live enrichment case. DEI-12 is next when that case is verified. The frozen PLAN and SPECs, final split and Jira states were preserved. See the [DEI-64 receipt](evidence/DEI-64/rollout.md#rotation-accepted-queue-and-remaining-ckan-gate).

## 2026-12-01 | Verify DEI-64 enrichment under the approved snapshot exception

- Katherine approved replay of the sealed CKAN source for DEI-64 AC-03 and continuation of the train. The pinned development fixture and the source manifest and record were verified. The separately observed live CKAN failures remain in the rollout receipt.
- The GKE in-pod FastAPI integration returned HTTP 200 in 11.781 seconds using the live E5, PostgreSQL and on-premises Qwen. Instrumentation and database read-back verified one lookup, one embedded delta, one reevaluation, a resolved gap and a verified citation. Base index counts and the final seal were preserved.
- DEI-64 reached the member evidence gate with four covered ACs. Retained Jira status and opened DEI-12 execution under the existing approved train. [DEI-64 replay receipt](evidence/DEI-64/rollout.md#approved-sealed-snapshot-enrichment-replay).

## 2026-12-01 | Implement DEI-12 request telemetry and private monitoring configuration

- The focused DEI-12 automated checks failed on absent correlated events, duration and backend metrics. The same assertions passed against the implementation. The complete CDKE suite passed 30 tests. The offline image contract smoke passed.
- Prepared fixed-outcome duration metrics, sanitized structured request events, scoped Alloy collection, Loki storage, Grafana correlation, and three Prometheus alerts for the existing GKE. Promtool checked the configuration and all three rules, Alloy validated its configuration, and the scoped Helm templates rendered. Runtime scrape, alert and dashboard evidence is still being collected.

## 2026-12-01 | Verify DEI-12 observability in GKE

- Deployed the revised API through the existing GitHub OIDC workflow. Prometheus scraped both the API and protected gateway and reported healthy runtime and backend states.
- All three alert rules fired and recovered with the planned controls: dedicated tunnel interruption, ten development abstentions and one transient test gap. The connector was restored and the fixture removed.
- Alloy and Loki delivered the authorized JSON event stream. Grafana returned four ordered events and 3.490879 seconds for the same cited development request and an associated Prometheus series for the answered outcome. Request ID was absent from the Loki index.
- DEI-12 passed all four criteria. Preserved Jira states and admitted DEI-67. [Runtime receipt](evidence/DEI-12/observability.md).

## 2026-12-01 | Verify DEI-67 autoscaling and stabilization in GKE

- Focused Helm RED failed on the absent ScaledObject. The unchanged test passed on the bounded in-flight Prometheus trigger. Helm lint and all 32 CDKE regression tests passed with Helm available in the runner.
- Installed the scoped KEDA release into existing GKE capacity and enabled the Helm-owned scaler. The external metrics API became usable. The controlled development probe produced 120 cited answers, a metric above threshold and four rescale events. API readiness went from one to three replicas and returned to one after withdrawal. The gateway and vLLM profile matched the pre-run read-back.
- Both DEI-67 criteria are covered. Retained Jira states and admitted DEI-14. [Runtime receipt](evidence/DEI-67/autoscaling.md).

## 2026-12-01 | Verify DEI-14 fixed capacity in GKE

- Focused RED failed at the missing versioned matrix. The unchanged GREEN checks verified the twelve-cell product, rejected replica drift and excluded capacity and timeout failures from successful throughput. CDKE regression passed 34 tests and the k6 image parsed the script offline.
- Ran 12 k6 jobs over the authorized hybrid path at fixed replicas with a sealed v1 development input and unchanged RTX 5090 profile. Observed 126 cited responses, six API 429s, 30 gateway 429s, zero timeouts and zero infrastructure failures. The bottleneck in the high-concurrency cells is documented against the protected gateway counters.
- Restored effective Helm parameters and reconciled the HPA at one ready replica. Verified all owned jobs and temporary test input objects were removed. Both criteria are covered. Preserved Jira states and admitted DEI-9. [Matrix receipt](evidence/DEI-14/fixed-capacity.md).

## 2026-12-01 | Complete the frozen DEI-9 evaluation and archive

- The focused RED failed on the missing evaluation contract. Unchanged seal, denominator, scoring and metadata tests passed in GREEN. The CDKE regression passed 38 tests and the archive guard rejected restricted fields and mismatched run keys.
- Verified the byte-level DEI-36 seals, selected split sizes and zero exact-title overlap. Froze scoring after the first development pilot reached kappa 1.00. Recorded the two isolated judge identities and retained independent grades privately.
- Ran all four 25-attempt cells from GKE on the RTX 5090 using the approved AWQ and GPTQ profiles, unchanged evidence selection and read-only corpora. Qwen v1 yielded 17 cited answers and three typed model-output failures. Gemma v1 yielded 20 cited answers. Both had five correct abstentions per cell. Restored the original protected Qwen profile after Gemma.
- Both judges scored all 97 responses eligible for the rubric. Final kappa was 1.00. Archived six sanitized versioned objects through the existing evaluation identities. The duplicate precondition returned 412, and the separate reader verified all six generations, checksums and bytes.
- All five criteria are covered. Preserved Jira states and admitted DEI-70. [Evaluation receipt](evidence/DEI-9/evaluation.md).

## 2026-12-01 | Complete DEI-70 final report and member evidence gates

- Reviewed the hybrid architecture, frozen corpus provenance, exact four integration receipts, the CKAN snapshot exception and the case chronology. The report identifies the historical local evidence, synthetic spike and real deployment.
- Checked platform deployment, E5, storage restore, the twelve-cell capacity test, monitoring, KEDA and GKE cost assumptions. Cross-checked the six case archive generations, 25,629 bytes, exact successful write and read counts and Class A/B estimate. Documented rollout, temporary resource cleanup and the manual operating window.
- Reviewed the four frozen evaluation cells, 97 paired responses and artifact checksums. Checked relative links and anchors, absence of sealed inputs and report scope. DEI-70 AC-01 through AC-03 are covered. The next gate is consolidated independent QA and CR.

## 2026-12-01 | Consolidated independent QA cycle 1

- Recorded the independent Fail receipt for candidate `6d1c66a`. P1 through P5 flagged enforceable frozen input custody, CKAN failure state, the request budget, all-invalid aggregation and candidate CI/publication checks. The reviewer obtained read-only evidence and ran synthetic probes. The full repository checkpoint was captured during this first cycle.
- Moved QA P1 through P5 to Fixed with `bba6159fb2ce1206433fa3b150bb39c5a8b31154` and its candidate CI evidence. Forty-five local tests passed using the actual Docker fixture. The unchanged frozen measurement bytes and the original development and final sets passed verification without new final inference.

## 2026-12-01 | Consolidated independent code review cycle 1

- Recorded the independent Changes Requested receipt for `6d1c66a`, including seal, CKAN transaction, E5 contract, credential origin, database roles and candidate CI findings. Preserved the reviewer's publication-formatted Markdown.
- Moved CR P1 through P6 to Fixed with `bba6159fb2ce1206433fa3b150bb39c5a8b31154` and `e1404808be2da92ac1219e95d7a47d15577f2c8e`. The live PostgreSQL rollout established three scoped database logins. Hosted tests, builds and image smoke passed [on the runtime candidate](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46791475163). The push audit compared 13 commits with the public predecessor and verified that all 32 legacy flags were on 13 unchanged, already-public paths.

## 2026-12-01 | Consolidated independent QA cycle 2

- At `f7d6c14dc809a5400b75aadee86b30afec97bfb9` independent QA verified 43 of 47 criteria and passed P2 and P4. It found the direct evaluator CLI bypass, implicit commit seam, missing timestamped clean publication scan and a discovery outage without invalid-cell disposition. Pre/post checkout status including ignored entries and report digests matched during the cycle. The original independent response was retained.
- Marked QA P2 and P4 Done based on that Pass. Moved P1, P3, P5 and P6 to Fixed with `2a4ff16adcba2f6a2b1e2706eeb9ca4f426684af`. Five regression cases failed on the previous implementation. After correction, the local Docker-backed suite and [hosted candidate regression](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46795113736) passed with 50 tests, including the late-commit and outage paths. Before publishing that candidate, a separate canonical changed-snapshot scan recorded zero secret or metadata findings.

## 2026-12-01 | Consolidated independent code review cycle 2

- Independent CR passed P2 through P6 at `f7d6c14dc809a5400b75aadee86b30afec97bfb9`. It reproduced the historical unguarded executable and the cross-case rank alignment failure in a partial matrix. Stored the original cycle after matching the pre/post checkout checkpoint.
- Marked CR P2 through P6 Done based on that Pass. Moved P1 and P7 to Fixed with `2a4ff16adcba2f6a2b1e2706eeb9ca4f426684af`. The historical measurement code remains recoverable at its original revision. The current entry point rejects direct invocation and aligns retained valid metrics to the sealed case IDs. The original four final cells and GCS records were preserved.

## 2026-12-01 | Consolidated independent QA cycle 3

- Reviewed `ad8a4a6ea5366b457ae5de049aa29605206e0c28`. Independent QA observed 46 covered criteria and one partial criterion. P1, P5 and P6 passed and moved to Done. The write boundary P3 persisted in an injected commit stall. Both reviewer artifacts passed the exact before/after checkout, branch, HEAD, and report-digest comparisons.
- Moved P3 to Fixed with `d85b0356b5b4fbdb97bd85252eda2023157762c7`. A delayed commit in the real PostgreSQL route reproduced a durable write after 503 before the fix. The same regression passed with a server-enforced cutoff, leaving no gap or request event. The local Docker-backed regression passed 51 tests.

## 2026-12-01 | Consolidated independent code review cycle 3

- Independent CR at `ad8a4a6ea5366b457ae5de049aa29605206e0c28` passed P1 and P7. Moved both to Done. The previously resolved findings stayed closed, with the exact candidate CI, guard smoke and prior immutable archive verified.
- New P8 reproduced the late commit on the normal API path. Moved P8 to Fixed with `d85b0356b5b4fbdb97bd85252eda2023157762c7` after the PostgreSQL deadline and delayed-commit regression passed. The runbook explains the clock boundary and acknowledgement reconciliation.

## 2026-12-02 | Consolidated independent QA cycle 4 assessment

- Exact candidate `79e755354818425a3fb2b06fd77f05d769180580` completed [51 hosted tests and validation](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46798010940). The independent assessment observed 46 covered criteria, with DEI-6 AC-04 partial. The real Pg test covers rejection if commit reaches the database after expiry. P3 remains unresolved for a commit admitted before the cutoff with persistence or acknowledgement still pending at the HTTP deadline.
- The first reviewer host stopped before returning a complete QA artifact. A fresh read-only QA independently confirmed the disposition. Automatic review rejected writing that report because it treated three unchanged historical reviewer identifiers as private references. The prior QA artifact and history were preserved. The final qualification is recorded here as an independent assessment without claiming a stored cycle 4 QA artifact.

## 2026-12-02 | Consolidated independent code review cycle 4

- The independent report retained P8 as Fail on `79e755354818425a3fb2b06fd77f05d769180580` and opened no additional findings. The late durability and delayed acknowledgement cases were independently distinguished with an in-memory transaction double. Exact before/after branch, revision, full status and report-input checks matched.
- The [scoped OIDC workflow](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46798127532) successfully rolled out the candidate. A development-only GKE smoke returned the expected citation over the protected path and verified its durable request event. The approved DEI-64 enrichment evidence remains the sealed snapshot replay and the separately recorded live CKAN failure.
- The remaining issue affects the contract at the request deadline. The train handoff is on hold pending the maintainer's decision. No frozen SPEC, PLAN, final queries, measurements or Jira state changed within this review.

## 2026-12-02 | Approve focused DEI-6 AC-04 amendment

- Katherine approved the presented SPEC and PLAN diff in the execution conversation. The registered train bundle moved from 5d1c0bcf3fe3e015ba30c8eb839662f6d6feceafb0c2dd33504079fb421e54ef to c098dfe10ec3ebe657580aed66333e352abf69c642b88bfb93029748001cbc95. Only the DEI-6 SPEC and common PLAN changed.
- The amended behavior keeps synchronous PostgreSQL persistence inside the 60-second total deadline, reserves time before COMMIT, and gives an unconfirmed database outcome its own correlated HTTP 503 code. The earlier review evidence applies to its original contract and revision.

## 2026-12-02 | Implement and verify amended DEI-6 AC-04

- Added the 250 ms persistence reservation and the correlated persistence_outcome_unknown response for the approved synchronous 60-second contract. Confirmed PostgreSQL rejections keep backend_unavailable. Kept the database-side cutoff, preserved a genuine CKAN gap's request event correlation, and updated OpenAPI and the operations runbook.
- The local development benchmark completed 240 real PostgreSQL transactions at 1, 4 and 8 concurrent sessions. The maximum measured guarded commit acknowledgement was 6.497 ms. Cleaned up the isolated container and volume.
- Focused tests reproduced the prior response and the missing reservation. The complete local suite passed 55 tests after implementation, including real PostgreSQL rejection, successful persistence with delayed or lost acknowledgement, and correlated evidence read-back. Details are in the [orchestration receipt](evidence/DEI-6/orchestration.md#dei-6-ac-04-approved-synchronous-deadline).
- The existing frozen evaluation and its report retain their historical evidence. Independent review and exact candidate hosted validation are the next delivery gates.

## 2026-12-02 | Prepare amended criterion for independent review

- Moved CR P8 to Fixed for fresh review under the approved amended requirement. The implementation is ed4ce1cebfe2faab4bfece5934e0d1908ca94ce5. The last full QA report retains P3's history, and the separate prior assessment remains in the previous entry. The fresh QA reviews P3 and AC-04 against the approved amendment and current PostgreSQL evidence.

## 2026-12-02 | Independent QA cycle 5 and approved bundle normalization

- Exact candidate 5b4355e1b55c81f9ffe2baf0315782ac21f46edf completed [55 hosted CDKE tests](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46898668746). QA marked P3 Pass under the amendment and identified the acknowledged-result and duplicate-ID cases as P7 and P8. Stored the independent artifact after exact checkout and report-input comparison.
- The approved Windows-patch bundle is c098dfe10ec3ebe657580aed66333e352abf69c642b88bfb93029748001cbc95. The canonical Git-blob bundle is e4f6404512e4aafc22e1ead71170f599cb34bc6e30ac2d1a2dc5fa40a3b443ad. A byte comparison after replacing CRLF with LF proved exact content equality across all 15 inputs. Only the two amended files needed that line-ending conversion. No wording or intent changed.
- Marked P3 Done and set P7 and P8 to Fixed with e412ed691aede42a35c23d822115c35aa4a5928d. The unchanged focused tests failed before that correction and passed after it. The fresh local suite passed 57 tests.

## 2026-12-02 | Independent code review cycle 5 and correlation correction

- Independent CR retained P8 as Fail at 5b4355e1b55c81f9ffe2baf0315782ac21f46edf after proving a stale request event could mask a later attempt with the same ID. Stored the independent report after checkout, branch, revision and report-input comparison.
- Set P8 to Fixed with e412ed691aede42a35c23d822115c35aa4a5928d. Ordinary and CKAN source-failure events now reject collision with a previously committed ID. The same transaction rolls back any provisional gap and request changes. Acknowledged outcomes remain available to the HTTP handler while post-commit logging or cleanup finishes. No cloud operation took place for this amendment.

## 2026-12-02 | Close QA findings at independent cycle 6

- Independent QA completed the scoped follow-up at b62c96a85b4c3f30fcda0735cc9644dc5ad48244. P7 and P8 passed and were marked Done. The accepted amendment does not depend on another frozen evaluation. The [exact candidate CI](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46901031028) passed 57 CDKE tests, image and chart checks, and the four course jobs. The final independent verdict follows the closure of accepted findings.

## 2026-12-02 | Close code review finding at independent cycle 6

- Independent CR verified the exact candidate b62c96a85b4c3f30fcda0735cc9644dc5ad48244. P8 passed and was marked Done. A later retry after an aborted attempt can use the same identifier because there is no durable event on the aborted attempt. The documented consumer behavior is to use a distinct identifier per attempt. The known limitations are preserved in the independent report. No new code review finding was opened in this cycle.

## 2026-12-02 | Consolidated independent QA closing cycle 7

- QA returned Pass at the single-PR handoff for d2073b2761440f826774d4f7537e0ac420148577. All 47 acceptance criteria due at this gate are covered and P1 through P8 are Done. The [exact hosted validation](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46902960430) passed the 57 CDKE tests and associated service, chart and coursework jobs. Kept the DEI-69 default-branch validation-only dispatch as a distinct post-integration observation.

## 2026-12-02 | Consolidated independent code review closing cycle 7

- Code review returned Ready at d2073b2761440f826774d4f7537e0ac420148577 with the findings closed. Stored the independent reports verbatim after their before and after checkout, branch, HEAD, and report-input comparisons. Verified that closing review changes left application, deployment, and approval inputs identical to the reviewed code candidate.
- The train is eligible for one PR. The approved synchronous contract and existing report with the original GKE and frozen evaluation outcomes are available in the same branch.
