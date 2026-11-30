# DEI-71 RAG port inventory

Observed by Codex at 2026-11-30T23:25:44Z. Source: the DEI-56 extraction inventory and CDKE archive commit f9403c44176436d127f6b4afdb08d3036e380c19. Git returned 252 tree blobs. The 252 extraction inventory references matched that tree. This map assigns 82 candidate artifacts to UNLu owners. The archived repository, the PostgreSQL volume and the merged GPU gateway remain source dependencies.

## Source and destination map

The blob column identifies the original bytes. Destinations are planned review points and may contain an adapted artifact. Review and validate each actual transfer under its owning member. Use the destination SHA-256 alongside the original blob SHA when adapting or sanitizing. Paths below are repository-relative. The map contains metadata and no copied source bodies.

| Archive path | Git blob | Decision | UNLu destination | Owner | Publication review |
|---|---|---|---|---|---|
| `corpus/manifests/ckan-20261126-local-v0.json` | `24b633dd44e31b296d925a45cb105ad0f8d32ad5` | Adapt to UNLu | `services/cdke/corpus/manifests/ckan-20261126-local-v0.json` | DEI-7 | Standard review before transfer |
| `corpus/manifests/v0.json` | `e9e8afdf62a470354c207cc387cfeaeacf6ab7f8` | Adapt to UNLu | `services/cdke/corpus/manifests/v0.json` | DEI-7 | Standard review before transfer |
| `corpus/manifests/v1.json` | `f2cc82623c0055fefcfe446e507f3ffc05f19bb2` | Adapt to UNLu | `services/cdke/corpus/manifests/v1.json` | DEI-7 | Standard review before transfer |
| `db/migrations/001_initial.sql` | `736f4d2301f0dc7d2ac2abb8e1551e4f7cf14257` | Adapt to UNLu | `services/cdke/db/migrations/001_initial.sql` | DEI-65 | Standard review before transfer |
| `db/migrations/002_cdke_state.sql` | `b3dd417e088679a4c1c14a7e63163675e0a7b37e` | Adapt to UNLu | `services/cdke/db/migrations/002_cdke_state.sql` | DEI-65 | Standard review before transfer |
| `docs/contracts/cdke-api.md` | `f7a1f4ea28d0fb178f47c56988a0db1b35567ed4` | Adapt contract | `services/cdke/openapi.yaml` | DEI-6 | Standard review before transfer |
| `docs/data/ckan-source-inventory.md` | `272d2d29593e0b9f87336f2db485b6c39e50a30a` | Adapt to UNLu | `docs/data/ckan-source-inventory.md` | DEI-7 | Standard review before transfer |
| `docs/data/corpus-versions.md` | `36a7d1b019c43d1dc037a3237ff4c3eee064f95c` | Adapt to UNLu | `docs/data/corpus-versions.md` | DEI-7 | Standard review before transfer |
| `docs/evaluation/judge-protocol-codex-v2.md` | `f54c5e19ac7ae46d05f9858a36705c0da942eebc` | Adapt to UNLu | `docs/evaluation/judge-protocol-codex-v2.md` | DEI-9 | Standard review before transfer |
| `docs/evaluation/rubric.md` | `06594a5c6434c371b557e4007b0dc0e445537584` | Adapt to UNLu | `docs/evaluation/rubric.md` | DEI-9 | Standard review before transfer |
| `evaluation/datasets/build_dei36.py` | `1054529c72a861c3cc19a4327b45d1a0a66d83c9` | Adapt to UNLu | `services/cdke/evaluation/datasets/build_dei36.py` | DEI-9 | request/response publication surface |
| `evaluation/datasets/catalog.json` | `1d24bd598f3d2261990e589722ab6fb2bfabacd2` | Verify seal; consider sanitized provenance | `Restricted catalog source reference` | DEI-7 | Dataset custody |
| `evaluation/datasets/development.json` | `f93d99858ae08ec228daec95a9fcb41fad7e4644` | Verify seal; access separately | `Restricted development input` | DEI-9 | Dataset custody |
| `evaluation/datasets/seal.json` | `72aa6e171bead9566789ce89c2a5584fd51c61e8` | Adapt hash-only manifest handling | `services/cdke/evaluation/` | DEI-9 | Dataset custody |
| `evaluation/datasets/sources.json` | `82ac7ab0a793f0a8becf4b1ad85d5ff4803c5334` | Verify seal; consider sanitized provenance | `Restricted evaluation source reference` | DEI-9 | Dataset custody |
| `evaluation/datasets/test_build_dei36.py` | `7a5e9c7b2518e0a5fa8d6ae22c255f496d6f19fe` | Adapt to UNLu | `services/cdke/evaluation/datasets/test_build_dei36.py` | DEI-9 | Standard review before transfer |
| `evaluation/sufficiency-policy.json` | `3f98136228ec983eda8ebdea2d5cc934a026c1d7` | Recalibrate on development | `services/cdke/evaluation/sufficiency-policy.json` | DEI-8 | Standard review before transfer |
| `loadtest/compose.yaml` | `8e6ad21eeeba85f333551ec574b2370651455a89` | Retain locally; use GKE harness | `Historical local load environment` | DEI-14 | private or loopback address |
| `loadtest/local-k6.js` | `a6df2059e9cedabaaf3e7f321d49c1e11252d754` | Adapt to fixed GKE matrix | `loadtest/cdke/local-k6.js` | DEI-14 | Standard review before transfer |
| `loadtest/matrix.json` | `3d3392d722a1e61b23d909f05ea805b2e98ba5d5` | Adapt to fixed GKE matrix | `loadtest/cdke/matrix.json` | DEI-14 | Standard review before transfer |
| `loadtest/nginx.conf` | `b025102b9296c7d251398da4d0cc853336c72132` | Retain locally; use common GKE entry | `Historical local balancer` | DEI-14 | Standard review before transfer |
| `loadtest/sample_metrics.py` | `c678ced99205f99f0658197a38939444004e8ecc` | Adapt to fixed GKE matrix | `loadtest/cdke/sample_metrics.py` | DEI-14 | Standard review before transfer |
| `models/embedding-manifest.yaml` | `b3f487a402c81265db3df240a8036398f361e404` | Adapt; pin and verify E5 | `services/cdke/models/embedding-manifest.yaml` | DEI-66 | Standard review before transfer |
| `ops/api/Dockerfile` | `97de600c130dd4985e72f54d1a7260b201aed09e` | Adapt app image | `services/cdke/Dockerfile` | DEI-69 | Standard review before transfer |
| `ops/corpus/Dockerfile` | `8c0b9b60300e2c672597efd6898cd93b01c328f5` | Adapt shared app/job image | `services/cdke/Dockerfile` | DEI-69 | Standard review before transfer |
| `ops/observability/alerts.test.yaml` | `31a49b1036bb1608ed9f35e0e51f134275a4d5d1` | Adapt with UNLu baselines | `observability/cdke/alerts.test.yaml` | DEI-12 | Standard review before transfer |
| `ops/observability/alerts.yaml` | `cfb9d0165488125080105d917324cded84f739bc` | Adapt with UNLu baselines | `observability/cdke/alerts.yaml` | DEI-12 | Standard review before transfer |
| `ops/observability/alloy.alloy` | `2bbcc26a3f7e7f3170b535d3230a26e32b4e32e9` | Adapt with UNLu baselines | `observability/cdke/alloy.alloy` | DEI-12 | Standard review before transfer |
| `ops/observability/grafana/cdke-local.json` | `a4ca5d736e6f34e7776ca19c387835ee2d7ac938` | Adapt with UNLu baselines | `observability/cdke/grafana/cdke-local.json` | DEI-12 | Standard review before transfer |
| `ops/observability/grafana/dashboards.yaml` | `e1c3e957d1a8ffffe42285b3597401818b8aecd1` | Adapt with UNLu baselines | `observability/cdke/grafana/dashboards.yaml` | DEI-12 | Standard review before transfer |
| `ops/observability/grafana/datasources.yaml` | `1abc23ee5cf9337600150101042851f0af40debf` | Adapt with UNLu baselines | `observability/cdke/grafana/datasources.yaml` | DEI-12 | Standard review before transfer |
| `ops/observability/loki.yaml` | `0b993de0ad06ce1b730efdeacd22646294675527` | Adapt with UNLu baselines | `observability/cdke/loki.yaml` | DEI-12 | private or loopback address |
| `ops/observability/prometheus.yml` | `3b46a23f7bc3cdb11de8e90d6626e55db68687f3` | Adapt with UNLu baselines | `observability/cdke/prometheus.yml` | DEI-12 | Standard review before transfer |
| `ops/proxy/nginx.conf` | `cc6e949b35b4b65dd0ed15d11a56842a4c855839` | Retain locally; use approved GKE Service | `Historical local proxy` | DEI-64 | Standard review before transfer |
| `ops/retrieval/Dockerfile` | `36e7391f081a7f583f060cd77f175f76963fc552` | Adapt CPU E5 image target | `services/cdke/Dockerfile` | DEI-66 | Standard review before transfer |
| `prompts/answer-v1.txt` | `f7fc9f4e3854012cbcfc71d73dfd97073a8d783d` | Adapt to UNLu | `services/cdke/prompts/answer-v1.txt` | DEI-6 | Standard review before transfer |
| `scripts/build_ckan_snapshot.py` | `a03cc67b0d07c8c1de58c302c6b9aed18fc7ffb3` | Adapt source policy | `services/cdke/scripts/build_ckan_snapshot.py` | DEI-7 | Standard review before transfer |
| `scripts/load_corpus_postgres.py` | `b22912b04a4c127edc42216ba1f49a0b7a3d1293` | Adapt version-scoped import | `services/cdke/scripts/load_corpus_postgres.py` | DEI-7 | Standard review before transfer |
| `scripts/materialize_corpus.py` | `9d899c181a5260cb36d163e1a7c90d82821f480a` | Adapt deterministic build | `services/cdke/scripts/materialize_corpus.py` | DEI-7 | Standard review before transfer |
| `src/cdke/api/__init__.py` | `21e397679f826a79444334ee52e53b31306f481d` | Port with contract review | `services/cdke/src/cdke/api/__init__.py` | DEI-6 | Standard review before transfer |
| `src/cdke/api/main.py` | `bd6cc04c77fa6bd9531b34eaadb52e8d111bb93b` | Port with contract review | `services/cdke/src/cdke/api/main.py` | DEI-6 | Standard review before transfer |
| `src/cdke/api/server.py` | `1fab2eeeab5a7a1af9815c39a338aab897f4c123` | Port with contract review | `services/cdke/src/cdke/api/server.py` | DEI-6 | Standard review before transfer |
| `src/cdke/corpus/__init__.py` | `46ba52f4d3890f248ac6381281fe0dc35aa8323b` | Port with contract review | `services/cdke/src/cdke/corpus/__init__.py` | DEI-7 | Standard review before transfer |
| `src/cdke/corpus/ckan.py` | `e4bfdf5e183e8efbe1a3824951812d23c732e0db` | Port with contract review | `services/cdke/src/cdke/corpus/ckan.py` | DEI-7 | request/response publication surface |
| `src/cdke/corpus/delta.py` | `716da1e62cf114bf89c227867acc8ee6b0f6a274` | Port with contract review | `services/cdke/src/cdke/corpus/delta.py` | DEI-7 | Standard review before transfer |
| `src/cdke/corpus/enrichment.py` | `324ef7af84e6c16e33ef1f9e2f1b2910af644701` | Port with contract review | `services/cdke/src/cdke/corpus/enrichment.py` | DEI-7 | Standard review before transfer |
| `src/cdke/corpus/gaps.py` | `3b7877444c544a8a4965407edbe95bd502a290e9` | Port with contract review | `services/cdke/src/cdke/corpus/gaps.py` | DEI-7 | Standard review before transfer |
| `src/cdke/corpus/index.py` | `50767f3833d6502f6977b8467c418031f109e2c9` | Port with contract review | `services/cdke/src/cdke/corpus/index.py` | DEI-7 | Standard review before transfer |
| `src/cdke/corpus/materialize.py` | `8c7bf32cd10c4d6f289e42d405becc6877019dea` | Port with contract review | `services/cdke/src/cdke/corpus/materialize.py` | DEI-7 | Standard review before transfer |
| `src/cdke/corpus/postgres.py` | `c04eb9ae760d6f6fbdf2eb99e982b51f0b62f803` | Port with contract review | `services/cdke/src/cdke/corpus/postgres.py` | DEI-7 | Standard review before transfer |
| `src/cdke/corpus/snapshot.py` | `489bf64d185409f32baafb1d2c0b907f642ce5c1` | Port with contract review | `services/cdke/src/cdke/corpus/snapshot.py` | DEI-7 | Standard review before transfer |
| `src/cdke/gateway/__init__.py` | `49f40c8b1820de0a4ceb4f083e8276af4a4d003f` | Port with contract review | `services/cdke/src/cdke/gateway/__init__.py` | DEI-6 | Standard review before transfer |
| `src/cdke/gateway/client.py` | `d773010b1b5c74a3b9a5c94ff356999253eaf9dd` | Port with contract review | `services/cdke/src/cdke/gateway/client.py` | DEI-6 | request/response publication surface |
| `src/cdke/inference/embeddings.py` | `6068e35ecb1573ee924ccf7569087c8e1b8215f2` | Adapt CPU backend | `services/cdke/src/cdke/embeddings/` | DEI-66 | Standard review before transfer |
| `src/cdke/orchestration/__init__.py` | `81e58983594297b68509c0b632eca7815d0a0d3e` | Port with contract review | `services/cdke/src/cdke/orchestration/__init__.py` | DEI-6 | Standard review before transfer |
| `src/cdke/orchestration/flow.py` | `8d8ff9019fe62d8ec27892aea7d119ab0adfcb21` | Port with contract review | `services/cdke/src/cdke/orchestration/flow.py` | DEI-6 | Standard review before transfer |
| `src/cdke/orchestration/source.py` | `b89208dd0816c141fc1da8d0a1afddd2b7084af2` | Port with contract review | `services/cdke/src/cdke/orchestration/source.py` | DEI-6 | Standard review before transfer |
| `src/cdke/retrieval/__init__.py` | `a6d1e3685529a19049d145faa5918216052e3a5f` | Port with contract review | `services/cdke/src/cdke/retrieval/__init__.py` | DEI-8 | Standard review before transfer |
| `src/cdke/retrieval/citations.py` | `186323123f795aa4caf4723515c1bb50e96601c9` | Port with contract review | `services/cdke/src/cdke/retrieval/citations.py` | DEI-8 | Standard review before transfer |
| `src/cdke/retrieval/embeddings.py` | `2c5cc4ddee4d8cf783410e81b3c98b34601823ea` | Port with contract review | `services/cdke/src/cdke/retrieval/embeddings.py` | DEI-8 | Standard review before transfer |
| `src/cdke/retrieval/hybrid.py` | `7ce83d98982de92dedb8e414900f4cbbc68a81fe` | Port with contract review | `services/cdke/src/cdke/retrieval/hybrid.py` | DEI-8 | Standard review before transfer |
| `src/cdke/retrieval/sufficiency.py` | `1b8c3a9c81249cf715036baf62d975a1940c8866` | Port with contract review | `services/cdke/src/cdke/retrieval/sufficiency.py` | DEI-8 | Standard review before transfer |
| `src/cdke/telemetry.py` | `7c80ac21d3c58c3a44d9cf2229e22cdffb444dff` | Adapt log/metric boundary | `services/cdke/src/cdke/telemetry.py` | DEI-12 | Standard review before transfer |
| `tests/api/test_predict.py` | `e8524b44a42b6cede858ad4947340b06e03ac1d5` | Adapt fixtures/selectors | `services/cdke/tests/api/test_predict.py` | DEI-6 | request/response publication surface |
| `tests/contracts/test_embedding_api.py` | `3f0325fa92e69c4932874c0f026283b6f11e0210` | Adapt fixtures/selectors | `services/cdke/tests/contracts/test_embedding_api.py` | DEI-66 | request/response publication surface |
| `tests/integration/test_backend_failure.py` | `5346be03bd77972fd3b5b40b877d2ee604b05396` | Adapt fixtures/selectors | `services/cdke/tests/integration/test_backend_failure.py` | DEI-6 | Standard review before transfer |
| `tests/integration/test_enrichment.py` | `99c02510c8fb97ad6be53e97112b86bcb2865a48` | Adapt fixtures/selectors | `services/cdke/tests/integration/test_enrichment.py` | DEI-7 | Standard review before transfer |
| `tests/integration/test_gap_vector_index.py` | `6dbc5b567d774aa5c5eafaf8a420284bb9eb99ed` | Adapt fixtures/selectors | `services/cdke/tests/integration/test_gap_vector_index.py` | DEI-7 | Standard review before transfer |
| `tests/integration/test_hybrid_retrieval.py` | `33b2f9c115977c0df2ecd17c84f8b660da02a423` | Adapt fixtures/selectors | `services/cdke/tests/integration/test_hybrid_retrieval.py` | DEI-8 | Standard review before transfer |
| `tests/integration/test_persistence.py` | `4f017cd0819a5ad0dc1ce416071d0cce10b3cf79` | Adapt fixtures/selectors | `services/cdke/tests/integration/test_persistence.py` | DEI-65 | Standard review before transfer |
| `tests/loadtest/test_local_matrix.py` | `6d7cf8dd5bc1d9574c29c09f6df9693266c88da8` | Adapt fixtures/selectors | `services/cdke/tests/loadtest/test_local_matrix.py` | DEI-14 | Standard review before transfer |
| `tests/unit/test_cdke_flow.py` | `989d42676201200a71b937fd8043efd6a183a056` | Adapt fixtures/selectors | `services/cdke/tests/unit/test_cdke_flow.py` | DEI-6 | Standard review before transfer |
| `tests/unit/test_citations.py` | `f5a66c6d983fc5257c782d8b6fba18d3d1c86ddf` | Adapt fixtures/selectors | `services/cdke/tests/unit/test_citations.py` | DEI-6 | Standard review before transfer |
| `tests/unit/test_corpus.py` | `33903e23702fa2ac0980dcc61aab4f1db09f23b3` | Adapt fixtures/selectors | `services/cdke/tests/unit/test_corpus.py` | DEI-7 | Standard review before transfer |
| `tests/unit/test_corpus_index.py` | `f25eecd3c479fa0ac71c23ed0e9cf17be48229f3` | Adapt fixtures/selectors | `services/cdke/tests/unit/test_corpus_index.py` | DEI-7 | Standard review before transfer |
| `tests/unit/test_corpus_materialize.py` | `81bec49f401d9aacde455ac8ae0c2b26c53929fd` | Adapt fixtures/selectors | `services/cdke/tests/unit/test_corpus_materialize.py` | DEI-7 | Standard review before transfer |
| `tests/unit/test_corpus_snapshot.py` | `c69f46c9bb9e20d744a7b8244a4e3373ede84487` | Adapt fixtures/selectors | `services/cdke/tests/unit/test_corpus_snapshot.py` | DEI-7 | Standard review before transfer |
| `tests/unit/test_postgres_index_loader.py` | `b9bd26bdb70f683d7b310d6e2828929c5f7d031c` | Adapt fixtures/selectors | `services/cdke/tests/unit/test_postgres_index_loader.py` | DEI-7 | Standard review before transfer |
| `tests/unit/test_retrieval_embeddings.py` | `274f50eb26f6fda790fe820bef563932db367904` | Adapt fixtures/selectors | `services/cdke/tests/unit/test_retrieval_embeddings.py` | DEI-8 | Standard review before transfer |
| `tests/unit/test_source_lookup.py` | `e938d3161c5c35aac2facc400586e8d360fe7eb8` | Adapt fixtures/selectors | `services/cdke/tests/unit/test_source_lookup.py` | DEI-6 | Standard review before transfer |
| `tests/unit/test_sufficiency.py` | `e7f2059a844eefc7f257d0237dbe27b12c8c3ca8` | Adapt fixtures/selectors | `services/cdke/tests/unit/test_sufficiency.py` | DEI-8 | Standard review before transfer |
| `tests/unit/test_telemetry.py` | `e987183fb02e700f31183771bed52ce0a49023b4` | Adapt fixtures/selectors | `services/cdke/tests/unit/test_telemetry.py` | DEI-12 | Standard review before transfer |

## Publication and historical evidence

The candidate review classified environment and credential-shaped fields, local addresses and paths, and code that handles bodies or headers. These markers require targeted review before any source transfer. Their presence alone does not establish that a credential or private payload is present. The pre-push check must inspect all outgoing commits and content again. Keep the original identity and record the sanitized output identity if evidence is explicitly carried forward. Logs, raw bodies and other controlled artifacts remain at the source.

| Review category | Candidate count |
|---|---|
| Dataset custody | 4 |
| private or loopback address | 2 |
| request/response publication surface | 5 |

| Retained source | Git blob | Reason |
|---|---|---|
| `evaluation/datasets/final.json` | `f1a2fc06b20ef09df229c2a6280747f1e57e44dc` | Restricted custody; do not read or copy during DEI-71 |
| `.env.example` | `0ef3e54048f2efb0f07c9f168d638d135555afbb` | Historical gateway configuration and potential secret fields |
| `ops/compose/compose.yaml` | `623fb1ebcfd2afd80e452b6b2c761aabbf3986a7` | Historical local Compose topology and volume |
| `docs/sdd/changes/DEI-2/DEI-10-secret-probe.json` | `6ef7c606fac2befa935ae199e49470099fa35500` | Historical credential probe |
| `scripts/local-checks/dei-6-eval-outage-probe.py` | `a5475811a38cf7d4f6af136cfe9c56b2962d9e4d` | Historical local outage receipt method |

## DEI-36 seal and access

The historical seal is `72aa6e171bead9566789ce89c2a5584fd51c61e8`. Its whitelist records SHA-256 for the catalog, development, final and sources files. The catalog, development and source digests matched their exact archive bytes. The development input contains 24 records. It can be mounted read-only from authorized custody during implementation. The review printed only digests, counts and metadata.

| Input | Recorded SHA-256 | DEI-71 verification |
|---|---|---|
| `catalog.json` | `f0e4450e1695121b48863089ac3cac0ab0021018694195d95865ace140805bb2` | Matched archive byte digest. |
| `development.json` | `6410a52795b158b8c4bde9a8d9d27b914ebfe8f686bb02152b399d4f51800c6a` | Matched archive byte digest. |
| `final.json` | `a23740167d73d23fa563bb6cd0f5765613cb18c47719652e66600c66035aab6e` | Referenced from seal and verified Git blob identity. Payload remained unopened. |
| `sources.json` | `3aed741a08c5052c8700930e1d28969559ceac6f956f89c94e1d16cb3b52cf7c` | Matched archive byte digest. |

Keep the 25 final questions and their expected answers in the restricted CDKE archive. Give the final evaluator access only under DEI-9 custody. At the final gate, hash the authorized read-only input directly with SHA-256 (for example, `Get-FileHash -LiteralPath $finalInput -Algorithm SHA256`), compare to the recorded seal and log the digest and equality only. Reject mismatch before parsing or scoring. Do not put the input, output bodies or credentials in UNLu, the evaluation artifact bucket, workflows, prompts used for calibration or public PR evidence.

## Local acceptance review

- DEI-71 AC-01. The source commit, extraction inventory object IDs and every selected destination/owner were checked against the archive tree.
- DEI-71 AC-02. The public candidate inventory carries only paths, object IDs, review flags and dispositions. No source-body transfer, sanitized derivative, live check or lab infrastructure operation was performed.
- DEI-71 AC-03. Catalog, development and source checksums matched. The permitted custody check confirms the final file's archived Git object identity and records its seal SHA-256. Its bytes are reserved for the later restricted evaluator.

Historical evidence and test fixtures must be attributed to the archived local setup. Each implementing member verifies its real UNLu checks. The current Jira record is To Do; Jira transition is separately scoped by the approved PLAN.
