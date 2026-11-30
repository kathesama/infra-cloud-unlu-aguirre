# DEI-69 Verify build, tests and recovery

Status: proposed, approval pending. Repository: `infra-cloud-unlu-aguirre`. Work item: [DEI-69](https://kathesama.atlassian.net/browse/DEI-69) under [DEI-2](https://kathesama.atlassian.net/browse/DEI-2). Common plan: [DEI-6 PLAN](../DEI-6/PLAN.md).

## Purpose and scope

Extend the existing GitHub Actions CI/CD for UNLu and validate the CDKE release in an isolated local k3s cluster before deployment of the application to GKE.

Outside this story: Cloud apply and GKE rollout, owned by DEI-64. Independent train-wide QA and CR follow all members.

Dependencies: DEI-6 application, DEI-68 identity definition and DEI-71 migration records. DEI-64 follows the CI and k3s checks.

## Acceptance criteria

| ID | Behavior / contract / criterion | Validation kind | Source |
|---|---|---|---|
| AC-01 | Version executable test selections for API, migrations, corpus, E5, retrieval, orchestration failure cases and evaluation fixtures. Run them in a clean local or GitHub Actions runner and retain command, revision and outcome. Prove the coursework test and image jobs retain their normal behavior. | automated_test | [DEI-69](https://kathesama.atlassian.net/browse/DEI-69) |
| AC-02 | Extend existing `ci.yml` and `deploy.yml` for `services/cdke/` and `helm/charts/cdke/`. Use a standard hosted runner to observe the candidate tests, image build and smoke. Keep coursework triggers and deployment defaults. Provide a validation-only `workflow_dispatch` for CI and use branch or pull-request CI to verify the candidate before it reaches the default branch. The separate cloud deployment uses Terraform, Helm and the DEI-68 GitHub OIDC binding and requires scope and cost approval. Retain the run and job outcomes. Use the equivalent clean local checks as fallback only if an observed account billing restriction prevents jobs from starting, and record that cause in the ADR. | runtime_check | [DEI-69](https://kathesama.atlassian.net/browse/DEI-69) |
| AC-03 | Prepare the versioned gate checklist and active PR template for a consolidated independent QA and code review after all 14 members have actual evidence. Carry the reviewed template and traceability to a single authorized PR. Require a documented pre-push check for every public push, including the initial CI branch push. Inspect the outgoing history, diffs, evidence and any public workflow artifacts/log output for secrets, IP addresses, private paths, request bodies and sealed final queries. Block publication on a finding. | review_check | [DEI-69](https://kathesama.atlassian.net/browse/DEI-69) |
| AC-04 | Before the first GKE rollout of the CDKE application, run its chart and k3s values in a fresh isolated k3s cluster via k3d. Use development fixtures and a generation stub. Observe rollout, liveness, readiness, a citation-bearing query and a rollback smoke. Record the chart/image revisions and verified cleanup of the temporary cluster. | runtime_check | [DEI-69](https://kathesama.atlassian.net/browse/DEI-69) and approved course proposal. |

## Edge cases and boundaries

| Case | Expected behavior | Related AC |
|---|---|---|
| Hosted runner denied by account billing | Run the equivalent clean local checks and record the billing evidence in the ADR. | AC-02 |
| Candidate dispatch is unavailable before default-branch registration | Exercise the candidate through the ordinary CI trigger and repeat manual dispatch after registration. | AC-02 |
| Build digest differs from the k3s smoke | Reject the release receipt. | AC-04 |
| Reviewers unavailable | Record the independence gap before handoff. | AC-03 |

## Related work and decisions

| Work item | Scope decision | Reference |
|---|---|---|
| [DEI-69](https://kathesama.atlassian.net/browse/DEI-69) | In scope | All applicable ACs above. |
| [DEI-50](https://kathesama.atlassian.net/browse/DEI-50) | In scope | AC-01, AC-02, AC-03, AC-04 |

## Approval and change control

Implementation and bounded delivery follow the common PLAN under DEI-6, pending approval of this exact SPEC. Required changes to scope or acceptance return to the affected approval gate. This file is the editable acceptance source for DEI-69.
