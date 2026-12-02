# DEI-6: QA

## Verdict

**Fail. Consolidated independent QA for single-PR handoff.** Cycle 2 covers 43 of 47 ACs. The remaining gaps are the packaged unsealed evaluation path, the write boundary after a typed request timeout, the pre-push verification for the published review head, and evaluation startup failures that escape cell classification. Exact-head hosted regression passed. The AC table carries current results. The earlier train summary, test tables, risk notes and recommendation retain the cycle 1 record.

## Reviewer identity

- Independent Codex Desktop QA subagent `/root/unlu_train_qa`, spawned by the implementing agent through `collaboration.spawn_agent` with paths, role, base and head. The desktop build and exact inherited model variant were unavailable to this subagent. The installed standalone executable reported Codex CLI `0.171.0`.
- Requested permissions were application read-only plus isolated local validation. The host provided a workspace-write sandbox with the target repository outside the writable roots, a writable temporary directory, restricted network access, and access to write-capable connectors. Actual invocations used read-only Git, shell, and GitHub metadata commands plus local checks. The Docker engine denied access. The reviewer did not read CR material or restricted operator inputs, and made no repository or provider writes.
- Reviewed range `d1a57abe85d3c16d4ef43d82c3a48adc9cfe6f85..6d1c66a7ec833b8ec04ebe2abf077e6e8bab5b8d`, excluding `REVIEW.md`. No prior QA report found. The scoped diff contains 124 files. The worktree's scoped tracked files matched HEAD.
- Approved SPEC/PLAN bundle SHA-256 `5d1c0bcf3fe3e015ba30c8eb839662f6d6feceafb0c2dd33504079fb421e54ef`, recomputed from all 15 committed blobs and matched to `STATUS.md`. PLAN SHA-256 `fdae01a73b2a0540def9c52551054ccb74f23be00183c73c8a426ea489a26ff3`. Per-SPEC digests are in Train Coverage.
- First reviewer wall-clock observation `2026-12-02T01:27:34Z`. Final observation `2026-12-02T01:30:39Z`. The spawn's exact start timestamp was unavailable to the reviewer. Reviewer-side post-run checks showed the same branch, head, and porcelain status including ignored paths. The shell and connector calls are recorded in the subagent transcript. After receipt, the implementing agent must perform the independently required host-side comparison.
- Cycle 2 used a fresh independent Codex Desktop subagent `/root/unlu_qa_cycle2`, spawned by the implementing agent with `collaboration.spawn_agent` for QA with paths and pinned revisions. The host's exact build and inherited model variant were unavailable. Its effective workspace-write sandbox excluded the review worktree and allowed private temporary output. The inventory contained write-capable tools. This run used read-only shell/Git, public Actions job/log/artifact reads and synthetic application probes confined to private temporary space. The subagent transcript records the invocations. Reviewer-side rechecks matched branch, head and complete porcelain status, including ignored paths. The implementing agent's host-side comparison remains pending. First recorded UTC observation `2026-12-02T02:07:42Z`. Final repository observation `2026-12-02T02:11:53Z`. Supplemental receipt review concluded during this same cycle.
- Cycle 2 reviewed `d1a57abe85d3c16d4ef43d82c3a48adc9cfe6f85..f7d6c14dc809a5400b75aadee86b30afec97bfb9` on `feat/DEI-6-unlu-cdke-cloud-train`. The approved 15-file bundle recomputed to `5d1c0bcf3fe3e015ba30c8eb839662f6d6feceafb0c2dd33504079fb421e54ef`. PLAN and all 14 per-SPEC digests match the earlier identity and Train Coverage rows. The SPECs, PLAN and 14 public per-member evidence files are unchanged since cycle 1. The comparison cleared `git diff --check`, matched the five registered public freeze references and resolved all 25 relative evidence and report links. No restricted inputs or provider changes were needed.
- Cycle 2 hosted CI. The [exact-head CI run](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46792075386) checked out `f7d6c14` and ran the pinned `uv run --python 3.12 --with-requirements services/cdke/requirements-api.txt --with pytest==8.3.4 python -B -m pytest services/cdke/tests -q -p no:cacheprovider` command. CDKE reported 45 passed at `2026-12-02T02:03:38Z` and the installed-image smoke passed at `2026-12-02T02:04:11Z`. Helm lint and both chart-profile validations passed. App and model passed five and six tests, respectively, and both image builds and health smokes passed. Publish was skipped and there were zero listed artifacts. The [OIDC deployment run](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46791839063) checked out `bba6159`, reported verified existing Terraform state at `2026-12-02T02:02:08Z` and completed the digest rollout. This is runtime-candidate evidence. The later diff changes a test and review documentation, with no application, chart or workflow changes.
- Cycle 2 focused execution. `python -B -m pytest -q -p no:cacheprovider -k "not all_invalid" services/cdke/tests/test_train_review.py services/cdke/tests/test_dei_9.py` returned 9 passed, 1 deselected, exit 0 on the reviewed head. Earlier local attempts encountered Windows collection/temporary-path errors. The same all-invalid test assertions passed with in-memory output, and four per-cell metadata objects were emitted. The hosted suite covers the real file-writing branch. A reviewer-authored temporary `python -B` seam probe returned exit 0 at `2026-12-02T02:11:17Z`. It reproduced the alternate unsealed input path, the late commit boundary and an unclassified discovery outage. It contacted neither PostgreSQL nor any provider. Cycle 2 verdict is Fail.

## AC coverage

Covered runtime criteria below cite retained operator receipts unless a fresh reviewer observation is explicitly identified. All rows in this table belong to cycle 2.

| SPEC AC | Status | Evidence or gap | Cycle |
|---|---|---|---|
| DEI-71 AC-01 | Covered | The archive-to-port inventory and public receipt are unchanged. Cycle 1 matched 82 mapped path and blob pairs in the 252-blob archive. See `cdke-port-inventory.md:3–92`. | 2 |
| DEI-71 AC-02 | Covered | The port inventory retains source custody, reviewed publication dispositions and permitted historical metadata. See `cdke-port-inventory.md:94–110,125–129`. The exact-head delivery audit is tracked in DEI-69 AC-03. | 2 |
| DEI-71 AC-03 | Covered | The unchanged inventory binds the development and final seal identities and describes a hash-only procedure. Cycle 1 verified the final Git blob by tree metadata. See `cdke-port-inventory.md:112–123`. | 2 |
| DEI-68 AC-01 | Covered | The retained approved scope binds platform, reviewed 25-create plan, storage costs and the 24-hour limit. See `authenticated-preflight.md:5–21,42–55` and the runbook. | 2 |
| DEI-68 AC-02 | Covered | The retained receipt covers separate IAM, denial and HTTPS. At `bba6159`, Actions run 46791839063 confirmed scoped OIDC and Terraform state verification. See `authenticated-preflight.md:33–38,66–75,91–104`. | 2 |
| DEI-68 AC-03 | Covered | The unchanged authorized rotation receipt records separate credentials, replacement, crossed denials and rejection of both retired credentials. See `authenticated-preflight.md:91–104` and `rollout.md:50–53`. | 2 |
| DEI-68 AC-04 | Covered | The retained infrastructure receipt binds versioning, separate IAM and allowed/denied fixture operations. See `authenticated-preflight.md:54,66–77`. | 2 |
| DEI-65 AC-01 | Covered | The GKE receipt binds the internal PostgreSQL Service, 10 GiB PVC, migrations and pgvector 0.8.7. Exact-head CI ran the updated migrations and validated the chart. See `postgres-gke.md:3–9`. | 2 |
| DEI-65 AC-02 | Covered | The unchanged GKE receipt records preserved PVC, source-target guard, distinct restore, matching digests and cleanup. See `postgres-gke.md:8–15`. | 2 |
| DEI-65 AC-03 | Covered | The retained RED/GREEN and replay checks cover versioned reconstruction. The exact-head hosted suite exercised migration replay and evaluator role isolation. See `postgres-local.md:9–15` and `test_dei_65.py`. | 2 |
| DEI-7 AC-01 | Covered | The unchanged source inventory and receipt record the catalog, eligibility, reader bounds and provenance. Hosted CDKE regression passed the source-policy fixtures. See `ckan-corpus.md:3–7`. | 2 |
| DEI-7 AC-02 | Covered | The unchanged corpus receipt records reproducible v0/v1 outputs and refusal to replace different outputs. The exact-head hosted suite passed the immutable replay case. See `ckan-corpus.md:8,11–13`. | 2 |
| DEI-7 AC-03 | Covered | Exact-head hosted PostgreSQL-backed `/predict` tests retain the open gap and `ckan_unavailable` event for authorized CKAN failure, roll back generation outages and make no frozen writes. The unchanged receipt covers replay and lineage. See `test_dei_6_postgres.py:64–131` and `ckan-corpus.md:9`. | 2 |
| DEI-66 AC-01 | Covered | The retained receipts bind the internal CPU image, model files, prefixes and vector constraints. Exact-head hosted tests passed, including correlated invalid-E5 503 cases. See `e5-local.md:5–9` and `e5-gke.md:3–7`. | 2 |
| DEI-66 AC-02 | Covered | Both pinned GKE index jobs and the successful embedding/cosine query while generation was unavailable remain evidenced. See `e5-gke.md:8,11–14,23`. | 2 |
| DEI-66 AC-03 | Covered | The two development samples report latency, RSS and the resulting memory and CPU configuration. See `e5-gke.md:9,16–23`. | 2 |
| DEI-8 AC-01 | Covered | Exact-head CI exercised the fusion and provenance tests. The unchanged calibration receipt binds the live E5 and PostgreSQL results. See `retrieval-development.md:3–7`. | 2 |
| DEI-8 AC-02 | Covered | The unchanged development-only receipt binds 0.852 to 24 development cases. Exact-head CI includes the retrieval and malformed-E5 technical-error cases. See `retrieval-development.md:8,11–18`. | 2 |
| DEI-8 AC-03 | Covered | The unchanged receipt covers identical selected evidence and both pinned context budgets. Exact-head CI includes the fit and typed overflow tests. See `retrieval-development.md:9`. | 2 |
| DEI-6 AC-01 | Covered | Exact-head CI verifies versioned OpenAPI, API image smoke and both classroom test/build paths. The coursework source trees are unchanged in the train diff. | 2 |
| DEI-6 AC-02 | Covered | The unchanged orchestration receipt covers prompt, citation, correlation, model/runtime and token metadata. Exact-head gateway and API tests and installed-image smoke passed. See `orchestration.md:7–8`. | 2 |
| DEI-6 AC-03 | Covered | Exact-head PostgreSQL tests and the retained orchestration/rollout evidence cover one enrichment and reevaluation, base index immutability, authorized source failure and frozen no writes. See `orchestration.md:9`, `rollout.md:60–65` and `test_dei_6_postgres.py:64–131`. | 2 |
| DEI-6 AC-04 | Partial | The API bounds the HTTP wait, propagates time to dependency adapters and retains admission while the worker exits. A synthetic connection seam reproduced a typed timeout followed by successful context-exit commit effects. P3 remains open. | 2 |
| DEI-69 AC-01 | Covered | Exact-head `ci.yml` run 46792075386 checked out `f7d6c14`. CDKE passed 45 tests, image contract/smoke and chart validation. Coursework passed 5 app and 6 model tests and both image health smokes. | 2 |
| DEI-69 AC-02 | Covered | For PR handoff, exact-head branch CI passed with publication skipped, and `bba6159` deployment completed OIDC, Terraform state verification and digest rollout. The validation-only dispatch is defined. The operator still verifies it after `main` registration under SPEC line 27 and PLAN lines 136 and 229. | 2 |
| DEI-69 AC-03 | Partial | Checklist, template, earlier push receipt and sanitized exact-head history reconciliation exist. Exact-head CI has zero artifacts and the fetched logs were inspected. The canonical outgoing check reports unchanged prior-public flags. The supplemental scoped secret scan was clean after the push. A successfully completed pre-push check remains unverified. P5 remains open. Single-PR publication follows the independent gates. | 2 |
| DEI-69 AC-04 | Covered | The unchanged receipt records isolated k3s readiness, a cited stub query, rollback, retained PVC and temporary cluster cleanup before GKE. Exact-head CI validated both chart profiles. See `ci-and-k3s.md:10–14`. | 2 |
| DEI-64 AC-01 | Covered | The retained k3s, initial GKE, readiness and index receipts cover the authorized rollout sequence. Actions run 46791839063 independently confirms the subsequent `bba6159` OIDC, Terraform state and Helm deployment. See `rollout.md:7,19–21` and `e5-gke.md:8,11–14`. | 2 |
| DEI-64 AC-02 | Covered | The unchanged rollout receipt records the 9/11 pinned Bruno replay, accepted live completions, both retired-token denials, no origin ports and the measured 54.925-second margin. See `rollout.md:34–55`. | 2 |
| DEI-64 AC-03 | Covered | Indexed citation and abstention were observed alongside the approved sealed-snapshot enrichment replay. The public receipt records live CKAN limitations. See `rollout.md:43–44,56,58–65`. | 2 |
| DEI-64 AC-04 | Covered | The unchanged receipt documents connector failure, breaker, zero durable writes, recovery and cited rollout/rollback smokes. See `rollout.md:46–48`. P3 concerns a separate timeout boundary. | 2 |
| DEI-12 AC-01 | Covered | The unchanged telemetry receipt and exact-head hosted checks support structured, bounded labels, correlated events and duration. See `observability.md:9,29–40`. | 2 |
| DEI-12 AC-02 | Covered | The retained receipt records protected gateway scraping and API readiness in GKE. See `observability.md:10`. | 2 |
| DEI-12 AC-03 | Covered | The unchanged GKE alert receipt records all three firing/recovery sequences, thresholds and windows. See `observability.md:14–27`. | 2 |
| DEI-12 AC-04 | Covered | The unchanged Grafana receipt binds ordered Loki events, request duration, metric-panel linkage and no indexed request IDs. See `observability.md:29–40`. | 2 |
| DEI-67 AC-01 | Covered | Exact-head CI runs the ScaledObject and Prometheus selector checks. The unchanged autoscaling evidence binds stabilization and the fixed gateway profile. | 2 |
| DEI-67 AC-02 | Covered | The retained runtime check records metric input, timestamps, ready replicas 1→3→1 and unchanged gateway capacity. See `autoscaling.md:6–28`. | 2 |
| DEI-14 AC-01 | Covered | Exact-head hosted tests cover the 12-cell matrix, replica drift, capacity and timeout classifications. See `k6.js:41–63` and `matrix.py:14–37`. | 2 |
| DEI-14 AC-02 | Covered | The unchanged runtime evidence records 12 live cells, 126 successes, capacity attribution, zero timeouts and KEDA restoration. See `fixed-capacity.md:12–50`. | 2 |
| DEI-9 AC-01 | Partial | The sealed launchers and finisher validate the registered inputs, and all five pinned public freeze references match. The packaged standalone evaluator still runs unverified rows directly through both corpus calls. P1 remains open. | 2 |
| DEI-9 AC-02 | Covered | Exact-head metric and metadata tests passed. The retained receipt ties denominators and metadata to the four historical cells. See `evaluation.md:53–62,74–91`. | 2 |
| DEI-9 AC-03 | Covered | The unchanged pilot receipt records twelve independent development pairs, first-round kappa 1.00 and both judge identities. See `evaluation.md:3–23` and `freeze.json:48–85`. | 2 |
| DEI-9 AC-04 | Partial | The four historical cells and 97 pairs remain supported. The fixed aggregator archives four known invalid dispositions without judge files or ranking. A gateway discovery outage still aborts before the cell can be marked invalid. P6. | 2 |
| DEI-9 AC-05 | Covered | The retained receipt records the six sanitized generations and checksums, separate writer/reader, duplicate 412 and exact read-back. See `evaluation.md:74–91`. | 2 |
| DEI-70 AC-01 | Covered | The report links hybrid architecture, source provenance, reproduction steps and four traceable cases with their evidence categories. Relative targets resolved. See `cdke-final-report.md:9–64`. | 2 |
| DEI-70 AC-02 | Covered | The report ties infrastructure, capacity, restoration/teardown and versioned storage to observed inputs and a bounded estimate. See `cdke-final-report.md:66–86,122–150`. | 2 |
| DEI-70 AC-03 | Covered | The report correctly presents the observed four valid cells, independent judge agreement, artifact receipts and the quantization caveat. See `cdke-final-report.md:88–120,133–143`. P6 affects the evaluator's future invalid-run path. | 2 |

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
  - Fail (reviewer, cycle 2, `f7d6c14`): The guarded GKE launcher rejected a synthetic substituted projection before evaluating it. The public executable `services/cdke/evaluation/cell_runner.py:146–152` retains the former unguarded stdin entry point and sits inside the production image via `services/cdke/Dockerfile.api:12`. Running that exact `__main__` with its dependency-work seam stubbed passed 25 unverified synthetic rows into `evaluate()` once for each corpus. Lines 57–59 enforce count and corpus only. All five hashes and the new supported launcher can be valid while a packaged executable still bypasses the seal. DEI-9 AC-01.
  - Fixed (author, 2026-12-02T02:29:08Z). `2a4ff16adcba2f6a2b1e2706eeb9ca4f426684af`: The in-image alternate executable now refuses direct use. The callable verifies the registered projection before loading runtime, and connects only as the assigned corpus evaluator. The original measured engine remains in Git and its freeze is unchanged. The previous fix left the direct CLI available.

- **P2 · Related · blocking · High. The composed API discards its CKAN failure record.**
  - New (reviewer, cycle 1, `6d1c66a`): `services/cdke/src/cdke/corpus/enrichment.py:45–51` uses `corpus/gaps.py:72–85` to stage `ckan_unavailable` inside the outer transaction opened in `api/server.py:60–89`. `orchestration/flow.py:37–41` raises on the result. The exception exits the PostgreSQL connection context, causing rollback of both the new open gap and the source-failure event. The standalone persistence fixture in `evidence/DEI-7/ckan-corpus.md:9` commits a direct-store outcome and therefore does not validate the normal `/predict` path. An operational CKAN outage is returned as the same generic infrastructure error as other dependencies and leaves no durable source-specific failure to observe or replay. DEI-7 AC-03.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: The real PostgreSQL route commits a previously detected evidence gap and classified source failure while returning infrastructure 503. The fixture proves that an unavailable generation gateway rolls back provisional gap and enrichment state.
  - Pass (reviewer, cycle 2, `f7d6c14`): `services/cdke/src/cdke/api/server.py:81–102` commits the detected evidence gap and classified CKAN failure together before returning the typed error. Exact-head Actions run 46792075386 passed the actual PostgreSQL route fixture in `services/cdke/tests/test_dei_6_postgres.py:64–131`. It verifies one open gap and one `source_failure/ckan_unavailable` row after the source 503, no provisional generation-outage writes, a successful retry, and frozen-mode counts unchanged. DEI-7 AC-03.
  - Done (author, 2026-12-02T02:29:08Z). Independent cycle 2 Pass for P2 at `f7d6c14dc809a5400b75aadee86b30afec97bfb9`.

- **P3 · Related · blocking · High. The 60-second budget begins after major stages of prediction.**
  - New (reviewer, cycle 1, `6d1c66a`): `services/cdke/src/cdke/api/main.py:165–166` awaits the complete worker without a shared deadline. `corpus/ckan.py:84–92` alone allows a 30-second timeout before E5 reindexing and reevaluation, and `gateway/client.py:80–94` starts a fresh 60-second generation budget afterward. Neither retrieval nor enrichment receives a remaining-deadline value. A degraded request can exceed the stated consumer deadline and occupy admission/request transaction resources past it. The operator's 54.925-second live margin came from the accepted warm batch and does not exercise slow pre-generation stages. DEI-6 AC-04, PLAN line 132.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: Prediction uses one consumer deadline. CKAN, embeddings and generation inherit the remaining budget. The timeout retains the slot until the worker exits and the PostgreSQL transaction checks the deadline before commit.
  - Fail (reviewer, cycle 2, `f7d6c14`): The outer HTTP wait and dependency clocks are shared, but `services/cdke/src/cdke/api/main.py:169–185` abandons the synchronous worker when the timer fires. `services/cdke/src/cdke/api/server.py:91–102` performs its last deadline check inside the context, before clean connection exit commits. A synthetic ASGI probe held an injected connection exit before its simulated commit effect. The request returned the typed 503 while that effect was absent. Releasing the seam then let its simulated commit complete. This probe made no PostgreSQL call or write and did not model waiting for acknowledgement of a COMMIT already submitted. The installed psycopg connection's clean `__exit__` calls `commit()` without a new request-deadline check. The current code leaves a window for request-event or gap state to commit after the caller sees infrastructure failure. DEI-6 AC-04.
  - Fixed (author, 2026-12-02T02:29:08Z). `2a4ff16adcba2f6a2b1e2706eeb9ca4f426684af`: Prediction owns its COMMIT explicitly after checking the remaining request budget, with the connection closing on an expired transaction. PostgreSQL statement and idle-in-transaction timeouts are bounded. The previous fix permitted implicit context-manager commit after the deadline check. Both commit ownership and a 503 before COMMIT are tested.

- **P4 · Related · blocking · Medium. All-invalid evaluation cannot generate the incomplete report.**
  - New (reviewer, cycle 1, `6d1c66a`): `services/cdke/evaluation/finish.py:58–67` excludes invalid cells from scoring. `finish.py:91–99` then calls `weighted_kappa` before assembling cell dispositions, and `protocol.py:91–97` raises for zero pairs. A synthetic zero-valid-results probe reproduced `Weighted kappa requires paired 0..4 ordinal scores`. A total outage or common prompt overflow yields no sanitized incomplete result with ranking suppressed. DEI-9 AC-04 and the incomplete-matrix case of DEI-70 AC-03.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: An all-invalid matrix saves four dispositions and no ranking or agreement. The test builds the archive without any judge files.
  - Pass (reviewer, cycle 2, `f7d6c14`): With four already-classified invalid cells, `services/cdke/evaluation/finish.py:94–114,171–184` archives four dispositions with null agreement, zero pairs and ranking disabled without requiring judge files. Exact-head Actions run 46792075386 passed the archive test in `services/cdke/tests/test_train_review.py:85–107`. Independent in-memory replay of its assertions emitted four metadata objects. P6 records a separate failure to classify a cell before aggregation. DEI-9 AC-04.
  - Done (author, 2026-12-02T02:29:08Z). Independent cycle 2 Pass for P4 at `f7d6c14dc809a5400b75aadee86b30afec97bfb9`.

- **P5 · Related · blocking · Medium. Exact delivery-head regression and public push evidence remain unverified.**
  - New (reviewer, cycle 1, `6d1c66a`): `docs/sdd/changes/DEI-6/evidence/DEI-69/ci-and-k3s.md:3–9` binds the hosted regression and publication review to `3cab2e6`. The path diff to `6d1c66a` adds or changes 38 service, evaluation, instrumentation, HPA, loadtest and workflow files. The retained later deployment receipts establish earlier deployments. They do not establish a fresh complete regression or a full outgoing public-push receipt for `6d1c66a`. The current-head CI lookup was inconclusive and Docker prevented the equivalent complete independent local suite. The checked-in publication checklist and template exist. Exact outgoing history, CI logs/artifacts and consolidated PR traceability still require evidence at the handoff gate. DEI-69 AC-01 and AC-03.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: Hosted tests, builds and image smoke passed [on the runtime candidate](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46791475163). The push audit compared 13 commits with the public predecessor and verified that all 32 legacy flags were on 13 unchanged, already-public paths. The test-only follow-up is `e1404808be2da92ac1219e95d7a47d15577f2c8e`.
  - Fail (reviewer, cycle 2, `f7d6c14`): GitHub Actions run 46792075386 proves the exact reviewed checkout and complete hosted regression. Retrieved CI logs and zero artifacts provide current hosted evidence. The exact outgoing two-commit receipt checks `bba6159..f7d6c14` and reconciles 32 scanner flags to 13 unchanged prior-public paths, with zero changed-path flags. Its canonical scanner result is failure and it does not record a completed successful pre-push secret check. The supplemental pinned Gitleaks 8.30.0 scan found zero issues across nine changed snapshots and two commit messages, but its recorded start `2026-12-02T02:12:16Z` follows GitHub's checkout of the public head at `2026-12-02T02:03:16Z`. This verifies retrospective changed-scope hygiene. The pre-push timing required by DEI-69 AC-03 and `pre-push-checklist.md:3` remains unverified. DEI-69 AC-01 is covered.
  - Fixed (author, 2026-12-02T02:29:08Z). `2a4ff16adcba2f6a2b1e2706eeb9ca4f426684af`: Pinned Gitleaks scanned all changed versions and commit messages before pushing the exact candidate. The earlier supplemental scan occurred after its push. [Hosted CI](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46795113736) passed on the changed candidate.

- **P6 · Related · blocking · High. An evaluator startup outage bypasses invalid-cell classification.**
  - New (reviewer, cycle 2, `f7d6c14`): `services/cdke/evaluation/cell_runner.py:74–81` checks database identity and live gateway discovery before the per-attempt infrastructure handling at lines 101–119. A synthetic `httpx.ConnectError` at `gateway_info()` escaped `evaluate()` before it could return an invalid cell. `services/cdke/evaluation/run_sealed_cell.py:17–22` then aborts before returning receipts, and `services/cdke/evaluation/run_cell.py:40–46` raises without persisting that model's cell outcomes. The finisher requires all four dispositions at `services/cdke/evaluation/finish.py:36–48`. A gateway already unavailable when the run starts therefore cannot produce the required sanitized incomplete outcome. DEI-9 AC-04.
  - Fixed (author, 2026-12-02T02:29:08Z). `2a4ff16adcba2f6a2b1e2706eeb9ca4f426684af`: Discovery and database outages retain invalid cell dispositions. Missing gateway and live index observations are marked explicitly. A no-network fixture confirms discovery failure produces an invalid cell without attempts.

## Cycles

- Cycle 1 · 2026-12-02T01:30:39Z · `6d1c66a7ec833b8ec04ebe2abf077e6e8bab5b8d` · Fail · 41 Covered, 6 Partial, 0 Not Covered · P passed 0 · P failed 0 · P opened 5.
- Cycle 2 · 2026-12-02T02:12:34Z · `f7d6c14dc809a5400b75aadee86b30afec97bfb9` · Fail · 43 Covered, 4 Partial, 0 Not Covered · P passed 2 · P failed 3 · P opened 1.
