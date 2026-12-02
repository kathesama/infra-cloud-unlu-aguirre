# DEI-6: code review

## Verdict

**Not ready for PR handoff.** The frozen evaluation entry points accept unverified inputs, the API rolls back CKAN failure records, malformed E5 responses escape the typed error contract, and hosted validation for the reviewed revision remains unverified.

## Reviewer identity

- Independent Alexandria CR, cycle 1. Spawned in a fresh context through Codex Desktop `collaboration.spawn_agent` for read-only review in `<repo>`. Host package path reported version `26.1120.6357.0`. The host did not expose the exact model identifier or start timestamp to this reviewer. Review ended 2026-12-02 UTC.
- Base `d1a57abe85d3c16d4ef43d82c3a48adc9cfe6f85`, head `6d1c66a7ec833b8ec04ebe2abf077e6e8bab5b8d`. Reviewed the common PLAN, all 14 member SPECs, the execution and CI evidence, and the final report. The diff excluded `QA.md`, `CHANGELOG.md`, and other review outputs. Restricted operator inputs were outside the review.
- Effective capabilities included sandboxed shell, GitHub read and write connectors, and web access. Only read operations and isolated local probes were used. Repository status observed during review showed the pre-existing `AGENTS.md` edit. The implementing agent owns the full before/after status and report checks. Tool invocations are recorded in this review session.

SHA-256 of the pinned Git blobs:

| Input | SHA-256 |
|---|---|
| DEI-6 PLAN | `fdae01a73b2a0540def9c52551054ccb74f23be00183c73c8a426ea489a26ff3` |
| DEI-6 SPEC | `607426de48a58d8703af4966c5d9c4dc142e4e7c004f56ffd025186d639ac583` |
| DEI-7 SPEC | `0141f25dabfba0280803869d0e61cff17820bbce1916485581337b64a9450e96` |
| DEI-8 SPEC | `f2b44fa38af9c20f5c0c646825cf94209f4d1561b6361ddd12e3eb8d1d8959ef` |
| DEI-9 SPEC | `8cf1ebe64a5fa19e9949e0ff87f24a42099c6f50b12aa3c2f1aaced57259f18d` |
| DEI-12 SPEC | `ca8c995413c6d342ee696d8adc3f39f8c75573852a59cddf5d0f11a844e9a055` |
| DEI-14 SPEC | `23d4355f5aa340e13df7520008f0901d678fad2d924bf693291a952725716c39` |
| DEI-64 SPEC | `6b7e7edf6f9f4019282cf31cf7be379876e6ca15b11fa2742546e8c5f5a79618` |
| DEI-65 SPEC | `c6c121ea03a31817a37214d8ae1ae83f7135ba76fdea514c5a4723790742cb98` |
| DEI-66 SPEC | `11aaa503fa9fd400aadd097d19e6dc10e4968764045f3048395061637071cd28` |
| DEI-67 SPEC | `abf7146c1788d4f165c975366fc7d5c55524aafc3f6db5cb57f8f17ce7924ac5` |
| DEI-68 SPEC | `e95814ae75bb7c71588d0df21dd11281481201a673e1d8583b94d1bc1ff666ae` |
| DEI-69 SPEC | `da47630039290cfc1d887b215ba807513ea7f891b611ff2206546a6baa771e32` |
| DEI-70 SPEC | `06a863b2f48cb7e78605cfdb9f190c2cbb786128fdd71d39dcec90362314c4a0` |
| DEI-71 SPEC | `20a4d5c7ffbdeacaaadc3fd18ddf0ab7f34172c247350247edceced5db340366` |

## Findings

- P1 · Related · blocking
  - New (reviewer, cycle 1). **High. The final evaluation entry points do not enforce the registered seal.** `services/cdke/evaluation/run_cell.py:146` deserializes a caller-supplied row list and dispatches it to both corpus cells. The only split check in `evaluate` is the count at line 58. `services/cdke/evaluation/finish.py:181` separately reads scoring truth without a digest comparison. `protocol.py:30` implements the necessary verification, but the entry points do not call it. An in-memory test confirmed that 25 empty synthetic rows pass dispatch to both cells. This breaks DEI-9 AC-01 and can give altered inputs a frozen-results provenance label under AC-04. Connect the verification to the executable input boundary, bind the approved seal to the rows passed into cells and scoring, and exercise changed bytes through those entry points.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: Local launcher verifies the original DEI-36 seal, splits and measurement bytes. The in-pod launcher independently verifies the projected final inputs. Finishing checks the original final truth and matches the score mask to valid cell responses. The original 25-row final input passed validation-only.

- P2 · Related · blocking
  - New (reviewer, cycle 1). **High. A CKAN failure discards the state written to record it.** `services/cdke/src/cdke/corpus/enrichment.py:49` writes `source_failure` through the gap store, then `services/cdke/src/cdke/orchestration/flow.py:40` raises. The PostgreSQL connection context in `services/cdke/src/cdke/api/server.py:60` consequently rolls back both the failure event and a newly created gap. DEI-7 AC-03 requires a persisted distinction between source absence, source failure, and replay. The open-gap metric only sees committed rows, so the synthetic-row alert drill at `docs/sdd/changes/DEI-6/evidence/DEI-12/observability.md:25` cannot establish that an actual CKAN failure feeds the alert. Persist the classified lookup failure at an explicit transaction boundary. Keep the required rollback of provisional enrichment when generation subsequently fails, and verify both paths through the real PostgreSQL adapter.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: The real PostgreSQL route commits a previously detected evidence gap and classified source failure while returning infrastructure 503. The fixture proves that an unavailable generation gateway rolls back provisional gap and enrichment state.

- P3 · Related · blocking
  - New (reviewer, cycle 1). **Medium. An invalid E5 response escapes the typed prediction contract.** `services/cdke/src/cdke/embeddings/client.py:25` assumes that a successful JSON body and each embedding entry are objects. `services/cdke/src/cdke/retrieval/hybrid.py:88` catches several dependency exceptions, while `AttributeError` escapes that handler and the endpoint handler at `services/cdke/src/cdke/api/main.py:177`. An offline HTTPX fixture returning HTTP 200 with JSON `[]` produced a raw `AttributeError`. The call therefore bypasses the documented correlated infrastructure response under DEI-8 AC-02 and DEI-6 AC-01. Validate response object shapes at the E5 adapter and cover invalid upstream schemas with a correlated API test.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154` and `e1404808be2da92ac1219e95d7a47d15577f2c8e`: Type checks on response objects and embedding rows produce the same correlated infrastructure 503 through the API in both malformed-response fixtures.

- P4 · Related · blocking
  - New (reviewer, cycle 1). **High. The generation credential destination is configurable beyond the approved origin.** `.github/workflows/deploy.yml:180` checks basic HTTPS URL syntax, and `services/cdke/src/cdke/api/server.py:133` loads the bearer and Access pair for any HTTPS host. `services/cdke/src/cdke/gateway/client.py:82` attaches all credentials to the first model-discovery request, before verifying the remote identity. A mistaken environment value can send the credential pair and bearer to a different HTTPS host before startup validation catches a problem. DEI-68 AC-02/03 and the PLAN scope egress and credentials to the approved Cloudflare path. Bind the credential-bearing client to the approved origin, including any authorized future rotation, and prove an unexpected destination fails before the first authenticated call.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: The application and OIDC deployment gate restrict the generation destination to the approved exact origin. The application rejects an alternative before reading any credential. The isolated stub remains separately scoped.

- P5 · Related · blocking
  - New (reviewer, cycle 1). **Medium. Runtime workloads receive the database bootstrap owner's credential.** `docs/operations/cdke-cloud-runbook.md:65` reserves the bootstrap owner for migrations and the restore drill. `helm/charts/cdke/templates/api.yaml:133` gives the continuously running API the same username and password used to initialize PostgreSQL at `helm/charts/cdke/templates/postgres.yaml:72`. The final runner uses that same role at `services/cdke/evaluation/run_cell.py:69` and depends on a client-side read-only transaction. This leaves the frozen data boundary in DEI-9 AC-01 dependent on the cooperation of a credential with ownership privileges. Use restricted runtime and evaluation roles, and exercise database-side denial of writes and out-of-scope reads for the evaluator.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: Migration 003 grants a restricted runtime login and separate evaluator roles with corpus row policies. Docker-backed PostgreSQL confirms evaluator write denial and corpus isolation. Three login roles were observed in the existing GKE StatefulSet. The API mounts a separate runtime Secret.

- P6 · Related · blocking
  - New (reviewer, cycle 1). **Medium. Current-candidate hosted validation is unverified.** `docs/sdd/changes/DEI-6/evidence/DEI-69/ci-and-k3s.md:3` ties the retained CI receipt to `3cab2e6`. The diff from that commit to `6d1c66a` includes workflow, application, Helm, and evaluation changes. I independently verified the historical job conclusions through the GitHub connector. Its candidate lookup is limited to PR events and returned no runs, and the unrestricted Actions lookup was unreachable. Under DEI-69 AC-01/02 and the current-revision handoff gate, attach the validation run and its test, API image smoke, coursework, and Helm job outcomes for the PR candidate.
  - Fixed (author, 2026-12-02T02:02:09Z). `bba6159fb2ce1206433fa3b150bb39c5a8b31154`: Hosted tests, builds and image smoke passed [on the runtime candidate](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46791475163). The push audit compared 13 commits with the public predecessor and verified that all 32 legacy flags were on 13 unchanged, already-public paths. The test-only follow-up is `e1404808be2da92ac1219e95d7a47d15577f2c8e`.

## Security Review

Reviewed the PostgreSQL role boundary, gateway credentials and destination, workload identity, public-release surface, archive bucket configuration, and restricted evaluation data flow. The scoped Cloudflare and GCP identity drills are supported by retained execution receipts. Findings P1, P4 and P5 affect the enforceable custody and credential boundaries.

## Test and CI Review

- Scoped `git diff --check` passed. Clean Python 3.12 collection found 38 tests. The non-Docker run had 32 passes, two Helm skips, and one `WinError 5` from the Windows sandbox at `materialize.py:39` during hard-link creation. The Docker fixtures and Helm runtime were outside this local validation.
- Confirmed P1 and P3 with offline synthetic checks. Compared the frozen runner, protocol, rubric, sufficiency policy, and judge-instructions hashes to `freeze.json`. All five matched.
- GitHub returned successful CDKE and coursework test/build jobs for the earlier hosted CI run, with publish skipped. It also returned a successful CDKE deployment job for the recorded OIDC run. Current-revision hosted CI remains unverified. [Candidate CI receipt](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46736261345), [OIDC deployment receipt](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46756019444/attempts/2)

## PR Readiness

The active PR template and publication checklist exist. Review of the archive inventory, GKE identity and storage receipts, PostgreSQL restore, E5, k3s, rollback, monitoring, KEDA and twelve load cells found supporting evidence for their recorded scopes. The DEI-64 enrichment receipt covers the approved sealed snapshot replay, and its recorded live CKAN attempts yielded no usable record. DEI-7 AC-03, DEI-8 AC-02, DEI-9 AC-01/04 and DEI-69 AC-01/02 remain partial, as do the affected identity, telemetry and final-report claims. The QA disposition and default-branch dispatch are separate handoff and post-integration checks.

## Engineering Rule Packs

Reviewed `clean-architecture.mini.md` CA-01 through CA-03, `working-effectively-with-legacy-code.mini.md` WELC-01 through WELC-03, `release-it.mini.md` REL-01 through REL-03, and `data-intensive.mini.md` DI-01 through DI-03. The principal gaps are failure propagation and preservation of the authoritative data boundary through the normal API and evaluation entry points.

## Complexity Review

The typed but disconnected seal helper and the nested transaction that silently loses the failure record are the significant complexity issues. A checked evaluation entry point and explicit failure-write ownership address both without adding another service. No `sdd-simplification:` markers appeared in the reviewed implementation paths.

## Design System Review

N/A. The train configures an operational Grafana dashboard and does not add a custom frontend. Reviewed the request-ID log lookup and linkage to the outcome-filtered metrics panel.

## Recommendation

**Not ready for PR handoff.** Resolve P1–P6 and obtain fresh affected checks on the deliverable revision.

## Cycles

- Cycle 1 · 2026-12-02 UTC · `6d1c66a7ec833b8ec04ebe2abf077e6e8bab5b8d` · Not ready · P passed 0 · P failed 0 · P opened 6.
