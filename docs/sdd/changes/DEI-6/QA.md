# DEI-6: QA

## Verdict

**Fail. Consolidated independent QA for single-PR handoff.** The reviewed implementation leaves gaps in final-evaluation seal enforcement, CKAN failure persistence, the total prediction deadline, and incomplete-evaluation reporting. The retained runtime receipts support the measured hybrid deployment and four historical evaluation cells. Current-head hosted regression and publication evidence remain unverified.

## Reviewer identity

- Independent Codex Desktop QA subagent `/root/unlu_train_qa`, spawned by the implementing agent through `collaboration.spawn_agent` with paths, role, base and head. The desktop build and exact inherited model variant were unavailable to this subagent. The installed standalone executable reported Codex CLI `0.171.0`.
- Requested permissions were application read-only plus isolated local validation. The host provided a workspace-write sandbox with the target repository outside the writable roots, a writable temporary directory, restricted network access, and access to write-capable connectors. Actual invocations used read-only Git, shell, and GitHub metadata commands plus local checks. The Docker engine denied access. The reviewer did not read CR material or restricted operator inputs, and made no repository or provider writes.
- Reviewed range `d1a57abe85d3c16d4ef43d82c3a48adc9cfe6f85..6d1c66a7ec833b8ec04ebe2abf077e6e8bab5b8d`, excluding `REVIEW.md`. No prior QA report found. The scoped diff contains 124 files. The worktree's scoped tracked files matched HEAD.
- Approved SPEC/PLAN bundle SHA-256 `5d1c0bcf3fe3e015ba30c8eb839662f6d6feceafb0c2dd33504079fb421e54ef`, recomputed from all 15 committed blobs and matched to `STATUS.md`. PLAN SHA-256 `fdae01a73b2a0540def9c52551054ccb74f23be00183c73c8a426ea489a26ff3`. Per-SPEC digests are in Train Coverage.
- First reviewer wall-clock observation `2026-12-02T01:27:34Z`. Final observation `2026-12-02T01:30:39Z`. The spawn's exact start timestamp was unavailable to the reviewer. Reviewer-side post-run checks showed the same branch, head, and porcelain status including ignored paths. The shell and connector calls are recorded in the subagent transcript. After receipt, the implementing agent must perform the independently required host-side comparison.

## AC coverage

Covered runtime criteria below cite retained operator receipts unless a fresh reviewer observation is explicitly identified. All rows belong to cycle 1.

| SPEC AC | Status | Evidence or gap | Cycle |
|---|---|---|---|
| DEI-71 AC-01 | Covered | `cdke-port-inventory.md:3–92`. Independent archive tree check found 252 blobs and matched all 82 mapped path and blob pairs. | 1 |
| DEI-71 AC-02 | Covered | `cdke-port-inventory.md:94–110,125–129` records the publication review and source custody. The inventory retains metadata and dispositions. | 1 |
| DEI-71 AC-03 | Covered | `cdke-port-inventory.md:112–123` records SHA-256 identities and restricted hash-only procedure. Independently matched the final Git blob by tree metadata. | 1 |
| DEI-68 AC-01 | Covered | `authenticated-preflight.md:5–21,42–55` and the runbook bind zone, sizing, reviewed 25-create plan, cost envelope and 24-hour window. | 1 |
| DEI-68 AC-02 | Covered | `authenticated-preflight.md:33–38,66–75,91–104` records scoped trust, identity denial and outbound HTTPS. Independently observed successful OIDC, Terraform refresh and Helm job steps. | 1 |
| DEI-68 AC-03 | Covered | `authenticated-preflight.md:91–104` and `rollout.md:12,50–53` record credential separation, replacement, revocation, crossed denials and runtime read-back. | 1 |
| DEI-68 AC-04 | Covered | `authenticated-preflight.md:54,66–77` records versioning, separate IAM and allowed/denied fixture operations. | 1 |
| DEI-65 AC-01 | Covered | Independently rendered the chart. `postgres-gke.md:3–9` records local-only service, Bound 10 GiB claim, migrations and pgvector 0.8.7 in GKE. | 1 |
| DEI-65 AC-02 | Covered | `postgres-gke.md:8–15` records preserved PVC, same-source guard, isolated restore, matching digests and teardown. Private original capture remains under operator custody. | 1 |
| DEI-65 AC-03 | Covered | `postgres-local.md:9–15` records replay/rebuild and unchanged-assertion RED/GREEN. The independent database rerun was limited by Docker engine permissions. | 1 |
| DEI-7 AC-01 | Covered | The source inventory and `ckan-corpus.md:3–7` document the catalog, eligible records and provenance. Fresh local CKAN policy tests passed. | 1 |
| DEI-7 AC-02 | Covered | `ckan-corpus.md:8,11–13` records two identical v0 and v1 replays and preservation of a conflicting output. Independent immutable replay encountered a sandbox hard-link permission denial. | 1 |
| DEI-7 AC-03 | Partial | Direct fixture and live approved snapshot replay support lineage, successful enrichment and final-mode protection. The composed API rolls back the CKAN failure event and gap, P2. | 1 |
| DEI-66 AC-01 | Covered | Eight local acceptance cases passed independently. `e5-local.md:5–9` and `e5-gke.md:3–7` bind the pinned CPU image, model files, prefixes and vector behavior. | 1 |
| DEI-66 AC-02 | Covered | `e5-gke.md:8,11–14,23` records both pinned rebuild jobs and a successful embedding and cosine lookup while generation was unavailable. | 1 |
| DEI-66 AC-03 | Covered | `e5-gke.md:9,16–23` records two development samples, latency, RSS and applied resource values. | 1 |
| DEI-8 AC-01 | Covered | Fresh tests exercised deterministic fusion and provenance. `retrieval-development.md:3–7` records matching E5 and PostgreSQL live read-only results. | 1 |
| DEI-8 AC-02 | Covered | Fresh sufficiency and technical failure tests passed. `retrieval-development.md:8,11–18` binds 0.852 to the sealed 24-case development split. | 1 |
| DEI-8 AC-03 | Covered | Fresh context-budget unit tests passed. `retrieval-development.md:9` records identical input evidence and both pinned template budgets. The database-backed frozen path remains covered by the historical receipt. | 1 |
| DEI-6 AC-01 | Covered | Independently matched generated OpenAPI to the committed schema and ran 11 coursework tests. The course files are unchanged in the base-to-head diff. | 1 |
| DEI-6 AC-02 | Covered | Fresh API/gateway/citation tests and `orchestration.md:7–8` support versioned prompt, provenance, model/runtime identity and correlation. | 1 |
| DEI-6 AC-03 | Covered | `orchestration.md:9` and `rollout.md:60–65` record one enrichment and reevaluation, immutable base indexes and frozen-mode no writes. The source-failure persistence defect is covered under DEI-7 AC-03. | 1 |
| DEI-6 AC-04 | Partial | Gateway breaker, edge 524 classification, capacity/context distinction and transaction rollback have evidence. The total budget starts after retrieval and enrichment, P3. | 1 |
| DEI-69 AC-01 | Partial | Independently observed earlier hosted CDKE and classroom successes. Later commits change executable CDKE/test inputs. Complete regression at reviewed head is unverified, P5. | 1 |
| DEI-69 AC-02 | Covered | Observed two hosted candidate CI runs and the OIDC deploy steps. Workflow and receipt preserve coursework defaults. Default-branch dispatch follows registration after merge. | 1 |
| DEI-69 AC-03 | Partial | Template and checklist exist. The initial pre-push scan and earlier hosted artifacts are evidenced. Consolidated handoff and publication evidence for the exact final outgoing range remain pending, P5. | 1 |
| DEI-69 AC-04 | Covered | `ci-and-k3s.md:10–14` binds the pre-GKE isolated k3s rollout, stub citation, rollback, PVC and temporary-cluster cleanup. Both chart profiles rendered in QA. | 1 |
| DEI-64 AC-01 | Covered | Earlier isolated k3s, the observed OIDC/Terraform/Helm job, `rollout.md:7,19–21` and `e5-gke.md:8,11–14` cover deployment, readiness and index jobs. | 1 |
| DEI-64 AC-02 | Covered | `rollout.md:34–55` records a 9/11 pinned Bruno replay, authorized live completions, both retired-token denials, no origin ports and 54.925 seconds of observed margin for the accepted live batch. | 1 |
| DEI-64 AC-03 | Covered | `rollout.md:43–44,56,58–65` records indexed answer, abstention and human-approved sealed-snapshot enrichment replay. Live CKAN remains an operational limitation. | 1 |
| DEI-64 AC-04 | Covered | `rollout.md:46–48` records real connector failure, breaker, zero durable writes, recovery and successful cited rollout and rollback smokes. | 1 |
| DEI-12 AC-01 | Covered | Fresh telemetry tests passed. `observability.md:9,29–40` supports the allowed log fields, bounded labels and request timing. | 1 |
| DEI-12 AC-02 | Covered | `observability.md:10` records successful protected scraping and readiness metrics. Independently observed the linked OIDC deployment job. | 1 |
| DEI-12 AC-03 | Covered | `observability.md:14–27` records three firing and recovery transitions with conditions and windows. | 1 |
| DEI-12 AC-04 | Covered | `observability.md:29–40` records a Grafana request-ID lookup, ordered Loki events, duration and linked Prometheus series. | 1 |
| DEI-67 AC-01 | Covered | Independent Helm lint, cloud render and focused tests verified target, Prometheus query, bounds and stabilization. Retained evidence binds the fixed gateway profile. | 1 |
| DEI-67 AC-02 | Covered | `autoscaling.md:6–28` records timestamps, input metric, 1→3→1 ready replicas and unchanged gateway profile. | 1 |
| DEI-14 AC-01 | Covered | Fresh matrix tests passed. `k6.js:41–63`, `matrix.py:14–37` and the fixed-capacity receipt support distinct capacity/timeout classifications and observed replica checks. | 1 |
| DEI-14 AC-02 | Covered | `fixed-capacity.md:12–50` records all 12 cells, 126 successes, admission attribution, zero timeouts and KEDA restoration. | 1 |
| DEI-9 AC-01 | Partial | The operator receipt documents seal checks, read-only input and index comparisons. The versioned evaluator entry points accept unverified input, P1. | 1 |
| DEI-9 AC-02 | Covered | Fresh metric and metadata tests passed. `evaluation.md:53–62,74–91` records retrieval denominators and the four per-cell metadata objects. | 1 |
| DEI-9 AC-03 | Covered | `evaluation.md:3–23` and `freeze.json:48–85` record twelve independently judged development pairs, first-round kappa 1.00 and the judge identities. Original scoring inputs remain restricted. | 1 |
| DEI-9 AC-04 | Partial | The receipt supports four measured valid cells and 97 paired judgments. An all-invalid run cannot generate its required incomplete report, P4. | 1 |
| DEI-9 AC-05 | Covered | `evaluation.md:74–91` records six generations, separate writer/reader, duplicate `412` and exact read-back. Originals remain with the authorized reader. | 1 |
| DEI-70 AC-01 | Covered | `cdke-final-report.md:9–64` links the hybrid ADR, corpus recipe, four integration cases and evidentiary distinctions. Relative links resolved. | 1 |
| DEI-70 AC-02 | Covered | `cdke-final-report.md:66–86,122–150` ties infrastructure, capacity, observed teardown and versioned storage to measured inputs and an explicit cost estimate. | 1 |
| DEI-70 AC-03 | Covered | `cdke-final-report.md:88–120,133–143` links the observed valid matrix, judge agreement, quantization caveat and archive receipts. This documents the actual four valid cells. P4 concerns the evaluator's invalid-run branch. | 1 |

## Train Coverage

Tracker values come from the reviewed `STATUS.md` and were not independently refreshed.

| Member | SPEC SHA-256 | AC status | Member evidence | Tracker state | Remaining gate |
|---|---|---|---|---|---|
| DEI-71 | `20a4d5c7ffbdeacaaadc3fd18ddf0ab7f34172c247350247edceced5db340366` | 3 Covered | RAG port inventory | To Do | Train QA |
| DEI-68 | `e95814ae75bb7c71588d0df21dd11281481201a673e1d8583b94d1bc1ff666ae` | 4 Covered | Authenticated preflight and OIDC job | To Do | Train QA |
| DEI-65 | `c6c121ea03a31817a37214d8ae1ae83f7135ba76fdea514c5a4723790742cb98` | 3 Covered | PostgreSQL local and GKE receipts | To Do | Train QA |
| DEI-7 | `0141f25dabfba0280803869d0e61cff17820bbce1916485581337b64a9450e96` | 2 Covered, 1 Partial | CKAN corpus and rollout | To Do | P2 |
| DEI-66 | `11aaa503fa9fd400aadd097d19e6dc10e4968764045f3048395061637071cd28` | 3 Covered | E5 local and GKE receipts | To Do | Train QA |
| DEI-8 | `f2b44fa38af9c20f5c0c646825cf94209f4d1561b6361ddd12e3eb8d1d8959ef` | 3 Covered | Development retrieval calibration | To Do | Train QA |
| DEI-6 | `607426de48a58d8703af4966c5d9c4dc142e4e7c004f56ffd025186d639ac583` | 3 Covered, 1 Partial | API orchestration and live recovery | To Do | P3 |
| DEI-69 | `da47630039290cfc1d887b215ba807513ea7f891b611ff2206546a6baa771e32` | 2 Covered, 2 Partial | Hosted CI, K3s and publication checklist | To Do | P5, single PR, post-registration dispatch |
| DEI-64 | `6b7e7edf6f9f4019282cf31cf7be379876e6ca15b11fa2742546e8c5f5a79618` | 4 Covered | Rollout and approved CKAN replay | To Do | Train QA |
| DEI-12 | `ca8c995413c6d342ee696d8adc3f39f8c75573852a59cddf5d0f11a844e9a055` | 4 Covered | Observability | To Do | Train QA |
| DEI-67 | `abf7146c1788d4f165c975366fc7d5c55524aafc3f6db5cb57f8f17ce7924ac5` | 2 Covered | Autoscaling | To Do | Train QA |
| DEI-14 | `23d4355f5aa340e13df7520008f0901d678fad2d924bf693291a952725716c39` | 2 Covered | Fixed-capacity matrix | To Do | Train QA |
| DEI-9 | `8cf1ebe64a5fa19e9949e0ff87f24a42099c6f50b12aa3c2f1aaced57259f18d` | 3 Covered, 2 Partial | Evaluation and versioned archive | To Do | P1, P4 |
| DEI-70 | `06a863b2f48cb7e78605cfdb9f190c2cbb786128fdd71d39dcec90362314c4a0` | 3 Covered | Final report | To Do | Train QA |

## Test Evidence

### Execution Evidence

| Command or named check | Outcome | Exit code or N/A | Observer | UTC observation | Revision or input digest |
|---|---|---|---|---|---|
| `git diff --check` over exact review range | Clear | 0 | QA | 2026-12-02 01:27–01:30 | Reviewed base to head |
| Committed SPEC/PLAN, freeze file references, archive metadata and report/evidence relative link checks | Approved bundle matched. Five of five freeze references matched. 82 of 82 archive map rows matched. No missing relative file targets. | 0 | QA | 2026-12-02 01:27–01:30 | `6d1c66a`, archive `f9403c4` |
| `python -B -m pytest services/cdke/tests -q -p no:cacheprovider` | 33 passed, 2 Helm-dependent skips, 1 CKAN hard-link permission denial, 2 Docker fixture setup errors | 1 | QA | 2026-12-02 01:27–01:30 | `6d1c66a` |
| Same CDKE suite with Helm added to PATH, omitting Docker fixture files and the denied hard-link case | 34 passed, 1 deselected | 0 | QA | 2026-12-02 01:27–01:30 | `6d1c66a` |
| Independent OpenAPI test from the Docker fixture file, selected with `-k ac01` | 1 passed, 1 deselected | 0 | QA | 2026-12-02 01:27–01:30 | `6d1c66a` |
| `python -B -m pytest -q -p no:cacheprovider app/tests model/tests --tb=short` | 11 passed | 0 | QA | 2026-12-02 01:27–01:30 | `6d1c66a` |
| `ruff check services/cdke loadtest/cdke --no-cache` | Passed | 0 | QA | 2026-12-02 01:27–01:30 | `6d1c66a` |
| Helm 3.19.0 lint and k3s/cloud renders | Passed. Cloud fixture mounted credentials in memory and omitted the local fixture gateway Secret. Enabled render contained the ScaledObject. | 0 | QA | 2026-12-02 01:27–01:30 | `6d1c66a` |
| Evaluation entry-point seam and no-valid-pairs probes | Reproduced acceptance of unverified rows into both corpus calls and failure to produce an incomplete result with zero valid pairs | 0, diagnostic completed | QA | 2026-12-02 01:27–01:30 | `6d1c66a` |
| Installed image smoke | Earlier hosted execution passed. Direct Windows attempt could not resolve the container `/app` paths. Docker fixture/image path remained unavailable. | 1 for host-only attempt | QA | 2026-12-02 01:27–01:30 | `6d1c66a` |

### CI Evidence

| Workflow | Run | Revision | Outcome | Observer | UTC observation |
|---|---|---|---|---|---|
| Candidate `ci.yml` | 46736261345 | `3cab2e6`, from receipt | App/model test and build/smoke plus CDKE regression, image smoke and chart validation succeeded. Publish skipped as expected. Connector listed zero artifacts. | QA, GitHub Jobs/Artifacts | 2026-12-02 01:27–01:30 |
| Later candidate `ci.yml` | 46754005851 | Earlier rollout candidate, exact SHA unavailable in the jobs response | Both classroom tests and builds and CDKE job succeeded. Publish skipped. | QA, GitHub Jobs | 2026-12-02 01:27–01:30 |
| CDKE deployment | 46756019444 | Earlier rollout candidate | Scoped input validation, OIDC authentication, Terraform drift check and Helm rollout succeeded. Coursework jobs skipped. | QA, GitHub Jobs | 2026-12-02 01:27–01:30 |
| Observability deployment | 46776530913 | Earlier observability candidate | CDKE deploy succeeded, coursework jobs skipped, zero listed artifacts. | QA, GitHub Jobs/Artifacts | 2026-12-02 01:27–01:30 |
| Current-head CI | Unverified | `6d1c66a` | The PR-filtered connector returned no run. `gh run list` failed to reach the GitHub API. The PR-filtered result does not establish whether a push run exists. | QA | 2026-12-02 01:27–01:30 |

## Risk Review

- The portal remains an internal Kubernetes service. The retained evidence records provider-scoped identities, rotated credentials and authorized GKE recovery. QA inspected receipts and read-only Actions metadata. Runtime provider state, private screenshots, restricted score sets and storage bytes were outside the review scope.
- The approved CKAN replay exercises deployed PostgreSQL, E5 and generation around the snapshot boundary. The live source returned no usable record for the measured development cases. Its operational failure is documented, and P2 identifies a separate persistence defect on that failure path.
- Capacity receipts provide descriptive results for repeated bursts with a fixed shared gateway. The recorded sample sizes and asynchronous Prometheus scrape caveat bound the interpretation. P3 affects stalls before gateway entry.

## Complexity Review

The API composition uses separate transport, retrieval and policy seams. The implementation reuses pgvector, PostgreSQL transactions, Helm, Prometheus and KEDA. P2 and P3 concern lifecycle ownership across those seams. No `sdd-simplification:` marker was present in the reviewed production and train paths.

## Engineering Rule Packs

- `clean-architecture.mini.md` CA-01, CA-02, CA-03. API, gateway, flow and evidence boundaries reviewed. P2 and P3 require correction to the composition behavior.
- `working-effectively-with-legacy-code.mini.md` WELC-01, WELC-02, WELC-03. Archive map, coursework characterization, test seams and teardown receipts reviewed.
- `release-it.mini.md` REL-01, REL-02, REL-03. Reviewed remote failure, breaker, replay and overload behavior. P2 and P3 remain unresolved.
- `data-intensive.mini.md` DI-01, DI-02, DI-03. Reviewed versioned projections, persistence and immutable-input boundaries. P1 and P2 remain unresolved.

## Design System Review

The change uses Grafana-native dashboard panels and variables. It introduces no project-owned frontend design system or token change. The retained receipt supports the operator's request-ID, duration and metrics navigation checks. Independent live Grafana interaction, accessibility and responsive inspection were outside this review.

## Gaps

The managed runner prevented fresh database fixture execution and Windows hard-link replay. Full candidate CI on the reviewed delivery head and publication review of the exact final outgoing range remain unverified. Provider operations, restricted originals, final grading inputs and post-merge default-branch dispatch were outside the independent execution scope.

## Recommendation

**Not ready for consolidated single-PR handoff.** Close P1–P5 on the affected revision, retain regression and publication evidence, and repeat the required independent review of the resulting head.

## Findings

- **P1 · Related · blocking · High. Final evaluation does not enforce its input seal.**
  - New (reviewer, cycle 1, `6d1c66a`): `services/cdke/evaluation/run_cell.py:57–66,146–152` reads caller-supplied `rows` and checks count and corpus. It never compares the submitted bytes to the canonical DEI-36 seal or compares frozen artifacts against the registered freeze before execution. `services/cdke/evaluation/finish.py:178–183` parses the external final file directly; the implemented `protocol.py:30–52` guard is exercised only by tests. A synthetic seam probe sent substituted rows through `execute()` and both corpus calls received those rows without a seal check. The archived execution has a separately reported operator preflight. Reproduction through the committed entry point can run the wrong split or changed freeze while appearing valid. DEI-9 AC-01.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: Local launcher verifies the original DEI-36 seal, splits and measurement bytes. The in-pod launcher independently verifies the projected final inputs. Finishing checks the original final truth and matches the score mask to valid cell responses. The original 25-row final input passed validation-only.

- **P2 · Related · blocking · High. The composed API discards its CKAN failure record.**
  - New (reviewer, cycle 1, `6d1c66a`): `services/cdke/src/cdke/corpus/enrichment.py:45–51` uses `corpus/gaps.py:72–85` to stage `ckan_unavailable` inside the outer transaction opened in `api/server.py:60–89`. `orchestration/flow.py:37–41` raises on the result. The exception exits the PostgreSQL connection context, causing rollback of both the new open gap and the source-failure event. The standalone persistence fixture in `evidence/DEI-7/ckan-corpus.md:9` commits a direct-store outcome and therefore does not validate the normal `/predict` path. An operational CKAN outage is returned as the same generic infrastructure error as other dependencies and leaves no durable source-specific failure to observe or replay. DEI-7 AC-03.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: The real PostgreSQL route commits a previously detected evidence gap and classified source failure while returning infrastructure 503. The fixture proves that an unavailable generation gateway rolls back provisional gap and enrichment state.

- **P3 · Related · blocking · High. The 60-second budget begins after major stages of prediction.**
  - New (reviewer, cycle 1, `6d1c66a`): `services/cdke/src/cdke/api/main.py:165–166` awaits the complete worker without a shared deadline. `corpus/ckan.py:84–92` alone allows a 30-second timeout before E5 reindexing and reevaluation, and `gateway/client.py:80–94` starts a fresh 60-second generation budget afterward. Neither retrieval nor enrichment receives a remaining-deadline value. A degraded request can exceed the stated consumer deadline and occupy admission/request transaction resources past it. The operator's 54.925-second live margin came from the accepted warm batch and does not exercise slow pre-generation stages. DEI-6 AC-04, PLAN line 132.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: Prediction uses one consumer deadline. CKAN, embeddings and generation inherit the remaining budget. The timeout retains the slot until the worker exits and the PostgreSQL transaction checks the deadline before commit.

- **P4 · Related · blocking · Medium. All-invalid evaluation cannot generate the incomplete report.**
  - New (reviewer, cycle 1, `6d1c66a`): `services/cdke/evaluation/finish.py:58–67` excludes invalid cells from scoring. `finish.py:91–99` then calls `weighted_kappa` before assembling cell dispositions, and `protocol.py:91–97` raises for zero pairs. A synthetic zero-valid-results probe reproduced `Weighted kappa requires paired 0..4 ordinal scores`. A total outage or common prompt overflow yields no sanitized incomplete result with ranking suppressed. DEI-9 AC-04 and the incomplete-matrix case of DEI-70 AC-03.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: An all-invalid matrix saves four dispositions and no ranking or agreement. The test builds the archive without any judge files.

- **P5 · Related · blocking · Medium. Exact delivery-head regression and public push evidence remain unverified.**
  - New (reviewer, cycle 1, `6d1c66a`): `docs/sdd/changes/DEI-6/evidence/DEI-69/ci-and-k3s.md:3–9` binds the hosted regression and publication review to `3cab2e6`. The path diff to `6d1c66a` adds or changes 38 service, evaluation, instrumentation, HPA, loadtest and workflow files. The retained later deployment receipts establish earlier deployments. They do not establish a fresh complete regression or a full outgoing public-push receipt for `6d1c66a`. The current-head CI lookup was inconclusive and Docker prevented the equivalent complete independent local suite. The checked-in publication checklist and template exist. Exact outgoing history, CI logs/artifacts and consolidated PR traceability still require evidence at the handoff gate. DEI-69 AC-01 and AC-03.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: Hosted tests, builds and image smoke passed [on the runtime candidate](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46791475163). The push audit compared 13 commits with the public predecessor and verified that all 32 legacy flags were on 13 unchanged, already-public paths. The test-only follow-up is `e1404808be2da92ac1219e95d7a47d15577f2c8e`.

## Cycles

- Cycle 1 · 2026-12-02T01:30:39Z · `6d1c66a7ec833b8ec04ebe2abf077e6e8bab5b8d` · Fail · 41 Covered, 6 Partial, 0 Not Covered · P passed 0 · P failed 0 · P opened 5.