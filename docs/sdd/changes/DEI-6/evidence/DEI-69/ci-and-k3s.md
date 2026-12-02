# DEI-69 CI and isolated k3s verification

The reviewed candidate is 3cab2e6b80a3fb96272e67f081d5ec10a7bc85f3. The public branch push was limited to validation after a complete review of the 18 outgoing commits. The local result is also available in the [publication checklist](../../pre-push-checklist.md).

| Criterion | Observed result |
|---|---|
| DEI-69 AC-01 | On the candidate, 28 local CDKE tests passed. The hosted CDKE regression, isolated image contract smoke and Helm validation each passed. The coursework app and model test and image/smoke jobs also passed. |
| DEI-69 AC-02 | [GitHub Actions validation run 46736261345](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46736261345) completed successfully on the pushed candidate. The coursework publish job was skipped on the feature branch. The candidate added a validation-only CI dispatch and an isolated CDKE deployment path. The dispatch read-back on the default branch follows registration after merge. The actual deployment and OIDC token exchange belong to DEI-64. |
| DEI-69 AC-03 | The active PR template and publication checklist were reviewed on the candidate. Gitleaks and the complete outgoing patch scan passed. A review of 1,508 hosted log lines detected zero restricted markers, and the run published zero workflow artifacts. Independent QA and code review remain the consolidated delivery gates. |
| DEI-69 AC-04 | The unique k3d cluster used the course Makefile, k3d 5.9.0, k3s 1.35.5+k3s1 and verified Helm 3.19.0. The chart used the k3s values, real CPU E5, disposable PostgreSQL and a synthetic generation endpoint. Four pods were Ready. The fixture returned a citation-bearing answer and correlation ID. A Helm upgrade changed API admission from 8 to 4, then rollback restored 8, retained the same PostgreSQL PVC and passed the same cited query. The cluster, network and attached local volumes were removed. |

The successful k3s rehearsal ran from 20:20:55 to 20:23:35 UTC on 1 December 2026. It imported the application and runtime input images by digest. The application used
`sha256:a1ec7d169cdb3ed4e249ff125d625d6f0f1eed0a54a919d36ae402ace1315f1c`. The runtime inputs used
`sha256:94dab0a63e232327176e8650bca120764ff8c9f4ffd3c602e5fd067f256a6a58`. The local E5 was the same DEI-66 CPU candidate, and PostgreSQL was the pinned DEI-65 image. The runtime inputs held only the approved catalog and verified tokenizer files. The rehearsed API image and chart are the inputs for the next authorized rollout.

The early Docker image probe discovered that the two chat templates require Jinja. The corrected candidate rendered both pinned templates inside the Linux image. The first k3s attempts stopped at Windows-side TLS trust and internal CLI invocation. Their temporary clusters were cleaned up. The successful run executed verified Helm and the bundled kubectl inside the disposable server with the server's own authenticated kubeconfig.

## Delivery candidate publication and regression

- Compared the previously published `f7d6c14dc809a5400b75aadee86b30afec97bfb9` with guarded-runner candidate `2a4ff16adcba2f6a2b1e2706eeb9ca4f426684af`. Alexandria inspected 389 outgoing snapshots. Its 32 full-tree path flags mapped only to unchanged files already on the public branch. Ran the pinned Gitleaks 8.30.0 engine on all 16 changed snapshot versions and both commit messages. The scoped scan produced zero metadata, path and secret findings.
- The scoped scan finished at `2026-12-02T02:19:41.840077+00:00`, ahead of the push starting at `2026-12-02T02:26:52.918508+00:00`. The published ref matched the candidate. The [hosted validation](https://github.com/kathesama/infra-cloud-unlu-aguirre/actions/runs/46795113736) completed successfully, including the 50 CDKE tests, chart checks, image smoke and course validations. Public artifact publication was skipped on the feature ref.
- A follow-up isolated k3s rehearsal on the earlier review candidate bootstrapped PostgreSQL, applied the runtime role migration, served a cited fixture response and repeated the request after Helm rollback. The original claim stayed bound and cleanup removed only the owned k3s cluster. The local host TLS probe failed verification on the first attempt. The successful rehearsal used the verified cluster TLS context from within its server container.
