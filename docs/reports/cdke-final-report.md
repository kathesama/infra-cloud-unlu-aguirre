# CDKE · Infrastructure final project report

CDKE answers questions about public metadata from Datos Argentina. It checks
whether retrieved evidence supports the requested field, records a knowledge
gap when evidence is insufficient, and can fetch, reindex and reassess once.
The deployed system used a private GKE application and an RTX 5090 serving
generation on premises. The work verified four frozen evaluation cells.

## Architecture and reproducibility

```mermaid
flowchart LR
    U[Authorized consumer] --> A[FastAPI and CDKE in GKE]
    A --> E[CPU multilingual E5]
    A --> P[PostgreSQL and pgvector]
    A --> C[Datos Argentina CKAN]
    A --> X[Cloudflare Access and Tunnel]
    X --> G[On-premises generation gateway]
    G --> V[vLLM on RTX 5090]
    M[Prometheus in GKE] --> A
    M --> X
    A --> L[Alloy to Loki and Grafana]
```

GKE owns the API, orchestration, embeddings, RRF retrieval, data and monitoring.
The on-premises service owns the generation contract, model weights and GPU
admission. It accepts JSON requests over the protected HTTPS route. Cloudflare
Access scopes inference and monitoring separately, and generation checks its
own bearer. The connector initiates outbound connections and the origin has
zero published ports. The consumer deadline is 60 s. Infrastructure failure
returns a typed error through the circuit breaker, with zero durable gap or
request-event records for the controlled generation failure. [Hybrid ADR](https://github.com/kathesama/cdke-models-api-service/blob/8733e7807f1c0323cc587928604638628329c026/docs/adr/hybrid-generation-boundary.md) · [GKE rollout receipt](../sdd/changes/DEI-6/evidence/DEI-64/rollout.md)

The authorized CKAN acquisition recorded 1,293 packages with source IDs, exact
URLs, acquisition and source timestamps, license and content hash. Of those,
664 qualified for use. Corpus v0 contained 667 title and notes chunks. Corpus
v1 applied the development-derived publisher, periodicity and license fields
and contained 2,659 chunks. PostgreSQL combined its Spanish text ranking with
pgvector through RRF (k=60, 80 candidates per branch, 20 fused results). The
exact title, requested field and cosine sufficiency rule selected at most one
record at threshold 0.852. Its identity and content hash follow the citation.
Development contained 24 questions, including eight absent examples.
[CKAN inventory](../data/cdke-ckan-inventory.md) · [Corpus reproduction](../sdd/changes/DEI-6/evidence/DEI-7/ckan-corpus.md) · [Retrieval and calibration](../sdd/changes/DEI-6/evidence/DEI-8/retrieval-development.md)

## Four integration cases

| Case | Correlation ID or receipt | Observed outcome |
|---|---|---|
| Indexed citation | `dei64-warm-indexed-9cec309cf7da` | GKE returned HTTP 200 with the expected v1 source citation in 3.712 s. |
| Enrichment and one reevaluation | `dei64-replay-56e58109c2a9` | GKE replayed one verified public record from the approved sealed snapshot at the CKAN transport boundary. Live PostgreSQL, E5 and vLLM produced one resolved gap, one indexed delta, one reevaluation and an HTTP 200 cited answer in 11.781 s. |
| Correct absence | `dei64-absent-73b6bc5a365b` | GKE returned HTTP 200 with an explicit abstention, null answer and zero citations. The permitted development request recorded its knowledge gap. |
| Generation interruption and recovery | `dei64-tunnel-down-a-f5a76b2e15`, `dei64-breaker-open-4330e09b3f`, `dei64-recovered-d51226460e` | The controlled connector stop caused the typed HTTP 503 and an open breaker. The database showed zero writes for the failed requests. After recovery and cooldown the cited query succeeded in 3.645 s. Rollout and rollback preserved the bound PostgreSQL PVC. |

Live CKAN returned no usable record across the 16 answerable development
source lookups and bounded retries. The approved replay verifies the
enrichment pipeline while the live source failure remains an operational
limitation. The historical local benchmark documented GPU feasibility,
DEI-63 used a synthetic stub to measure edge behavior, and DEI-64 measured
the real hybrid request path. The pinned Bruno replay passed 9 of 11 cases.
The original unsupported-method assertion expected 405 where the edge rejected
with 403. The synthetic completion failed, and a separate live development
batch returned four valid cited responses with 54.925 s of measured margin.
[Evidence by integration case](../sdd/changes/DEI-6/evidence/DEI-64/rollout.md) · [Archive and ownership inventory](../architecture/cdke-port-inventory.md)

## Platform, operations and capacity

| Area | Verified result |
|---|---|
| GKE and infrastructure | Terraform provisioned the reviewed 25-resource baseline in `us-central1`, including a private-node GKE Standard cluster with two fixed `e2-standard-4` workers, Cloud NAT, an artifact registry, distinct identities and the private evidence bucket. Helm deployed the API by immutable digest through GitHub Actions OIDC. |
| E5 on CPU | One internal `multilingual-e5-small` replica ran the pinned revision `614241f622f53c4eeff9890bdc4f31cfecc418b3`. The post-sizing sample measured p50 32.62 ms, p95 45.73 ms and peak container memory 588.04 MiB. The prior indexing sample reached 862.23 MiB container memory and 1,147.42 MiB service RSS. The selected request was 1,280 MiB with a 2 GiB limit and 500m CPU request. |
| PostgreSQL and pgvector | One StatefulSet used a bound 10 GiB PVC and pgvector 0.8.7. The primary kept its PVC through pod recreation. An isolated `pg_dump` and `pg_restore` replay matched schema, counts and representative digest. The temporary restore disk, namespace and dump were removed and read back. |
| Observability | Prometheus scraped the protected gateway with its separate identity. Alloy sent structured API events to Loki. Grafana showed the four ordered events for a cited request, 3.491 s duration and the matching Prometheus outcome series. Request IDs remained JSON fields. Gateway unavailability, high abstention and open-gap alerts each fired and recovered. |
| API autoscaling | KEDA consumed the in-flight Prometheus metric and moved the API from one to three ready replicas and back to one. The RTX 5090 gateway profile stayed fixed. |
| k3s and CI | Isolated k3s passed a cited fixture query, Helm upgrade and rollback with the same PVC, then the rehearsal cluster, network and volumes were removed. Hosted feature-branch Actions validation and real GKE OIDC deployment passed. The validation-only dispatch on the default branch follows registration after the maintainer merge. |

[Provisioning](../sdd/changes/DEI-6/evidence/DEI-68/authenticated-preflight.md) · [E5 measurements](../sdd/changes/DEI-6/evidence/DEI-66/e5-gke.md) · [PostgreSQL and original capture receipt](../sdd/changes/DEI-6/evidence/DEI-65/postgres-gke.md) · [Observability](../sdd/changes/DEI-6/evidence/DEI-12/observability.md) · [KEDA](../sdd/changes/DEI-6/evidence/DEI-67/autoscaling.md) · [k3s and CI](../sdd/changes/DEI-6/evidence/DEI-69/ci-and-k3s.md)

The fixed-capacity test exercised all 12 cells (one, two and three API replicas
by 1, 2, 5 and 10 concurrent requests). Of 162 attempts, 126 returned a verified
citation. Six API admission rejects occurred at one replica with ten concurrent
requests. The gateway logged 30 rejections across the ten-concurrent cells.
The three ten-concurrent cells each produced 18 valid completions and throughput
between 0.98 and 1.02 successful requests/s. There were zero timeouts and zero
typed infrastructure errors. The original KEDA settings and minimum replica
were restored. The measurement jobs and temporary fixture objects were absent
on read-back. [Complete matrix and restoration receipt](../sdd/changes/DEI-6/evidence/DEI-14/fixed-capacity.md)

## Frozen evaluation

The 25 final cases were disjoint from development, with 20 answerable and five
absent. The prompt, retrieval, corpus, threshold, parameters and judge protocol
were frozen before the first final read. Qwen3 14B AWQ and Gemma 3 12B GPTQ both
used 4-bit weights and vLLM 0.32.0 on the RTX 5090, sequentially. Endpoints
served identical selected evidence per query and corpus. Fallback was disabled.
Before and after each cell, the assigned index identity and database counts
matched. [Frozen protocol](../../services/cdke/evaluation/freeze.json) · [Evaluation and model receipts](../sdd/changes/DEI-6/evidence/DEI-9/evaluation.md)

| Model | Corpus | Cited answers / 20 | Correct abstentions / 5 | Typed output errors | Median cited answer (s) | Rubric mean for valid responses / 4 |
|---|---|---:|---:|---:|---:|---:|
| Qwen3 14B AWQ | v0 | 0 | 5 | 0 | N/A | 0.80 |
| Qwen3 14B AWQ | v1 | 17 | 5 | 3 | 2.366 | 4.00 |
| Gemma 3 12B GPTQ | v0 | 0 | 5 | 0 | N/A | 0.80 |
| Gemma 3 12B GPTQ | v1 | 20 | 5 | 0 | 3.017 | 3.96 |

Hit@1, Hit@5, Hit@10, Hit@20 and MRR were 1.00 for both corpora on the 20
answerable cases. These queries named their datasets explicitly. Corpus v1
made the necessary fields available for generation even though dataset-level
retrieval was already at ceiling. Qwen's three v1 errors occurred after the
gateway completed generation, at the output validation boundary. They count
in its 25 attempts. Rubric averages describe only valid responses. Gemma v1
returned all 20 cited answers, and Qwen v1 had the lower median among its
successful answers. AWQ and GPTQ are different quantization methods, so the
comparisons apply to the served profiles.

Both blinded agents assessed all 97 valid responses. Quadratic-weighted Cohen
kappa was 1.00 in the 12-response development pilot and again in the frozen
evaluation. The registered threshold was 0.61. The primary and independent
contexts used OpenAI GPT-6.2 Astra and GPT-5.6 Sol. The restricted score sets
retain per-dimension reasoning and agreement data. Grading was agent-performed.
[Full evaluation, metadata and generation/checksum receipts](../sdd/changes/DEI-6/evidence/DEI-9/evaluation.md#versioned-cloud-storage-archive)

## Costs, retained resources and evidence

The reviewed 24-hour environment estimate was USD 15.06 before credits, inside
the USD 25 operating envelope. The scope includes GKE workers, disks, registry,
NAT, Secret Manager, observations and object storage. The monitoring stack used
existing worker capacity and ephemeral storage. This is an estimate. A billing
invoice, production traffic distribution and long-term operating cost were
outside the observed receipt. [Cost assumptions](../operations/cdke-cloud-runbook.md) · [Authorized scope](../sdd/changes/DEI-6/evidence/DEI-68/authenticated-preflight.md#authorized-gcs-initialization-and-provisioning)

The versioned Standard regional bucket retained six verified generations
totaling 25,629 bytes: one configuration, one results summary and four cell
metadata objects. The writer completed six creates, the duplicate attempt
returned 412, and the independent reader made six metadata and six data reads.
At public Iowa list rates, six Class A writes cost approximately USD 0.000030,
12 Class B reads USD 0.0000048 and 30 days of current bytes USD 0.00000047.
That is about USD 0.0000353 for the observed successful operations and the
illustrative 30-day storage scenario. This calculation omits any unobserved
charges, credits and billing adjustments. Noncurrent generations have a 30-day
lifecycle rule. Current evaluation objects remain retained in the approved
bucket. [Google Cloud Storage prices](https://cloud.google.com/storage/pricing) · [Verified object generations and CRC32C](../sdd/changes/DEI-6/evidence/DEI-9/evaluation.md#versioned-cloud-storage-archive)

Temporary restore, index, load and archive staging objects were cleaned within
their respective checks. The original Qwen profile, connector alias and
private access path were restored after evaluation. The reviewed GKE environment
and artifact bucket remain available for the approved window, which ends at
09:57 Buenos Aires on 2 December 2026. The runbook records the manual cloud
teardown boundary. Original platform captures are retained privately because
they include operator details. Published tables and case identifiers are
derived from the recorded runtime receipts.
