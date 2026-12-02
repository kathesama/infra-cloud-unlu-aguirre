# CDKE cloud operations preflight

DEI-68 candidate. The GKE and provider actions in this document are pending an authenticated preview and explicit resource and cost authorization. This preflight covers an isolated UNLu deployment of the application. The RTX 5090 stays behind the on-premise gateway.

## Proposed platform and ownership

Use the repository-configured GCP project as a candidate. Confirm project ID, numeric ID, billing link, zone availability, quota and project owner with authorized read-only credentials. Use a dedicated Terraform root at `terraform/envs/cdke-dev/` and a distinct `cdke/dev` state prefix in an existing approved state bucket. Keep project CIDRs, backend configuration and credential inputs outside the Git tree. The dedicated root uses its own pinned Google provider to support DNS-only control-plane access, without changing the classroom roots or modules.

The proposal uses `us-central1-a` in `us-central1`, with a single zonal Standard GKE cluster and a fixed pool of two on-demand E2 standard nodes (4 vCPU and 16 GiB each). Cloud NAT provides outbound egress for private nodes through one reserved address. The Kubernetes control plane uses a DNS endpoint with IAM authentication. PostgreSQL, E5, Prometheus, Loki and the API are internal services. Use an authorized GKE pod or controlled port-forward for the first integration checks. No public GPU host binding or inbound port belongs to this plan.

Allowed application network use consists of DNS and HTTPS to the approved Datos Argentina CKAN host, the authenticated Cloudflare gateway hostname, and Google Cloud API endpoints. E5 artifacts and image pulls use authorized endpoints or the regional registry. Review actual workload egress policy before deploy. NAT performs outbound translation. Workload authorization remains enforced by IAM, Access and the gateway credential scopes.

The following workload requests are starting estimates for the three-replica ceiling. Check allocatable capacity after system pods and account for app pods during rollout, one E5 warmup and one indexing or load Job. Size or stagger jobs before enabling the live matrix.

| Component | CPU request | RAM request |
|---|---:|---:|
| FastAPI, three replicas | 3 x 250m | 3 x 512 MiB |
| E5, one CPU Deployment | 1000m | 2 GiB |
| PostgreSQL | 500m | 2 GiB |
| Prometheus, Alloy, Loki and Grafana combined | 1500m | 5 GiB |
| Available job allowance | 1000m | 2 GiB |

DEI-66 measures actual E5 requirements and adjusts values within the approved envelope. The cluster is an academic validation environment. Observe scheduler placement and admission before a load or evaluation run.

## Workload and deploy trust

The candidate declares distinct Kubernetes service account principals for API inference, Prometheus monitoring, the evaluation writer and the evaluation reader. Secret Manager grants accessor per named secret container. Terraform declares containers and policies only. Secret values and versions are provisioned separately through an authorized operator, with raw values kept out of state, logs and workflow artifacts. The connector identity remains on its host. E5 uses a separate download identity if required.

GKE principals based on namespace and service-account names can be shared by matching accounts in the same project workload pool. Confirm trusted cluster inventory and CDKE service-account uniqueness before apply. A conflicting or untrusted matching identity blocks this binding design. Verify the configured Google GitHub OIDC provider and deploy service account refer to the approved UNLu workflow, approved ref or environment, and proportionate resource roles. The candidate grants registry access only on the dedicated repository. Reuse the existing federated binding after verifying its trust scope. Resolve any broader binding through the project owner before work.

The versioned evaluation bucket uses regional Standard storage, uniform IAM and public access prevention. The writer receives object creation. A distinct reader verifies results. Use a create-if-absent precondition for each immutable run object. Retain live sanitized evidence until report acceptance and review it at 30 days. Expire noncurrent generations after 30 days and account for any soft-delete retention. Archive configurations, sanitized evaluation results and metadata only. Sealed input remains under DEI-9 custody.

## Proposed cost envelope

Estimate in USD for one 24-hour deployment window, two CPU nodes and no reserved discounts or credits. The table uses list rates and explicit allowances. It is a planning estimate. Record regional price confirmation and credit availability with the authenticated preview.

| Cost item and assumption | Estimate (USD) |
|---|---:|
| Zonal GKE control plane, 24 h × 0.10 | 2.40 |
| Two e2-standard-4 nodes, 48 node-hours × 0.134023 | 6.43 |
| 110 GiB balanced disk across boot/PVC/restore allowance, 0.10 per GiB-month, 24 h prorated | 0.36 |
| One NAT address, up to two VMs, 24 h and 10 GiB processed | 0.64 |
| Internet egress allowance, verify destination rate during preview | 2.50 |
| Regional registry, up to 5 GiB for up to 30 days | 0.50 |
| Cloud Storage, 1 GiB including retained versions, 1,000 Class A and 1,000 Class B requests, same-region reads | 0.03 |
| Secret versions and access allowance, including one rotation window | 0.70 |
| Logging, metrics and state/backup allowance | 1.50 |
| Estimated total | 15.06 |

Proposed approval envelope: **USD 25 maximum planned spend, 24 hours of live cluster runtime**, with explicit approval for extension. The estimate includes artifact retention and assumes no new Cloudflare subscription charges. Confirm the actual cloud billing and usage limits before apply. Monitor spend and stop expansion before reaching the agreed envelope. Google Cloud budgets are notifications. Use controlled teardown and resource review as the operational limit.

Rate references: [GKE](https://cloud.google.com/kubernetes-engine/pricing), [E2](https://cloud.google.com/products/compute/pricing/general-purpose), [persistent disks](https://cloud.google.com/products/block-storage), [Cloud NAT](https://cloud.google.com/nat), [network transfer](https://cloud.google.com/vpc/network-pricing), [Cloud Storage](https://cloud.google.com/storage/pricing), [Artifact Registry](https://cloud.google.com/artifact-registry/pricing), [Secret Manager](https://cloud.google.com/secret-manager/pricing) and [observability](https://cloud.google.com/stackdriver/pricing).

## Approval and rollback

1. An authorized operator obtains read-only cloud identity and verifies the project, existing state bucket, GCP APIs, quota, GitHub OIDC trust and the dedicated resource names. Check CIDR non-overlap and baseline inventory before materializing provider inputs.
2. Prepare the authenticated Terraform plan and record its identity, create/update/delete counts, estimated charges, exact project/zone, and teardown operator. Reject any course resource or unexpected provider change before asking for approval. Keep Terraform state, plan files and raw provider output outside the public repository.
3. After authorization, apply only the reviewed plan. Verify private nodes, DNS endpoint handling, egress, positive and negative IAM, bucket versioning and the **synthetic** separately authorized Access rotation proof before exposing real inference. DEI-64 owns the application rollout and real GPU verification.
4. At the end of the window, take the approved database backup and store the already sanitized report/evaluation references. Revoke temporary credentials, restore approved settings and tear down explicitly approved ephemeral dependencies after retention checks. The cluster has deletion protection. Disabling it and destroying ephemeral cloud resources requires the approved teardown scope. The bucket has force deletion disabled. Keep live artifacts and shared state or course resources under their documented retention policy. Confirm the resource inventory rather than assuming Terraform exit status proves cleanup.

## DEI-65 PostgreSQL rollout and isolated restore

The CDKE Helm chart provides a single PostgreSQL 16 StatefulSet with pgvector 0.8.7, an internal ClusterIP service and a headless service for its pod identity. GKE requests a 10 GiB ReadWriteOnce PVC from the CSI-backed standard-rwo storage class. The k3s overlay requests 2 GiB from local-path. The StatefulSet retains its PVC on scale-down and removal. The storage class deletes the underlying disk when its PVC is explicitly deleted. The PostgreSQL startup and readiness probes use loopback TCP, and the container runs as UID 999 without a service-account token or a published port.

The credential lives in an operator-provisioned Kubernetes Secret named cdke-postgres-auth in the chart namespace. Supply a generated password through its password key. The chart mounts the password read-only and reads it via POSTGRES_PASSWORD_FILE. The chart does not generate or publish credential values. Mount the bootstrap owner credential only in PostgreSQL and the operator-controlled index job. Use it for migrations, corpus reconstruction and the isolated evidence drill. The API mounts only cdke-postgres-runtime. Its normal login is cdke_app, which can write gap state, request events and enrichment deltas. Frozen requests and measurement probes use cdke_eval_v0 or cdke_eval_v1. PostgreSQL grants each evaluator only its assigned corpus and the identifiers used for gap and request counts.

Use the verified GKE context for both destinations. Install release cdke in namespace cdke and wait for statefulset/cdke-postgres to be Ready. Confirm that the service is ClusterIP, the claim is Bound and it uses the expected class and size. Apply the SQL files from services/cdke/db/migrations/ in sorted order using psql -X -v ON_ERROR_STOP=1 inside cdke-postgres-0 as the configured owner. Reapply the same files and verify versions 1 through 3, the vector extension and source/corpus version separation. The record ID from the historical index design includes the corpus version.

Before enabling the API for the first time on an existing release, run
`python -B services/cdke/scripts/prepare_database_roles.py --kubeconfig <file> --context <context>`
as the database operator. It applies migration 003 to that existing
StatefulSet and creates the namespaced runtime Secret if needed. Repeating
this command reuses the existing passwords. It works with the verified k3s
context as well. Install the PostgreSQL-only release and apply migrations
001 and 002 first when starting with an empty database. The automated
application rollout consumes these provisioned credentials and leaves
bootstrap ownership with the operator.


Run the authorized restart and restore drill with disposable rows only. Record the source pod UID, PVC UID, migration versions, row counts and representative digest. Recreate the exact source pod once and wait for Ready. Verify a different pod UID with the same PVC UID and identical fixture contents. Use pg_dump -Fc over a noninteractive kubectl exec with stdout redirected in Bash to the approved private operator destination. Record the final dump SHA-256. Keep the dump outside the repository.

Use a separate release in the isolated restore namespace. Before streaming the dump into pg_restore --exit-on-error, require the destination to match that exact namespace and the source and destination PostgreSQL system identifiers returned by pg_control_system() to be present and different. Reject any alias or ambiguous result before issuing restore writes. Compare schema versions, extension, fixture counts and representative digests on both systems. Verify the source digest still matches its pre-restore value. Remove only the temporary restore rollout, its PVC and the synthetic dump after capturing the sanitized receipt. Reconcile the deletion of the temporary disk and preserve the source PVC for the following CDKE member.

## DEI-66 build and rebuild E5

Build the E5 image from the CDKE service root and provide the approved model directory as the e5model named context. The build copies the pinned weights and tokenizer files only from that context, together with the upstream model card. Keep source snapshots, corpus projections and development inputs outside the image and the public repository. Verify the model revision against the [upstream E5 tree](https://huggingface.co/intfloat/multilingual-e5-small/tree/614241f622f53c4eeff9890bdc4f31cfecc418b3).

    docker buildx build --load --tag cdke-e5:local --file services/cdke/Dockerfile.e5 --build-context e5model=<verified-model-directory> services/cdke

The model loads offline on CPU after validating six artifact hashes. The internal service listens on cdke-e5 port 8080. POST /v1/embeddings accepts the pinned served model name, a query or passage input_type and a batch of raw strings. The service adds the protocol prefix and returns vectors of dimension 384 with unit norm. Health and readiness are available at GET /healthz. Service and Job are disabled by default. Use an immutable registry image digest for GKE.

Render one index Job per version with a distinct run ID and an ephemeral Secret containing only that version's exact gzip JSONL projection. Build the gzip from a DEI-7 projection in private storage. Mount the database credential from the existing secret, run the version through the internal E5 service and verify the job receipt against the public manifest. Check the PostgreSQL vector and lexical row counts separately. A mismatch rolls back the version transaction. Remove the temporary Job and payload Secret after recording results while retaining PostgreSQL and both verified projections. Start with the sizing values in the chart and record actual warm query latency and service and container memory using only the sealed development split.

The DEI-66 GKE sizing rollout verified an E5 request of 500m CPU and 1,280 MiB of memory with limits of two CPUs and 2 GiB. Keep the workload internal and reuse the validated sizing until new measurements justify a change. The [DEI-66 evidence](../sdd/changes/DEI-6/evidence/DEI-66/e5-gke.md) records both sample conditions and effective limits.

## CDKE observability in the authorized GKE cluster

Run bash observability/cdke/deploy.sh with the verified kube context and
approved GCP project ID. The script uses the existing cdke namespace and
deploys the private stack in observability. It uses ClusterIP services and
ephemeral storage. The Loki and Alloy configuration follows the coursework
baseline with CDKE-specific data, resources and log scope.

The Prometheus workload mounts credential files for the monitoring identity
through Workload Identity. Restart only its Deployment after rotating the
monitoring pair to load the current versions. Verify the cdke_gateway job
and the runtime availability series through the Prometheus target and query
APIs. DNS discovery scrapes each ready API replica on its headless metrics
service. The API's inflight metric has one series per target.

The CDKE observability dashboard accepts a development request ID and shows
its ordered Loki events and duration. The duration panel links to Prometheus
latency for the event outcome in the same dashboard time range. The
dashboard has no request ID label in Prometheus and Alloy only forwards the
structured CDKE event stream from the API container. Access Grafana through
an authorized local port-forward and use the chart-generated credentials
from the protected namespace.

Prometheus evaluates three rules every 15 seconds. Gateway scrape or runtime
unavailability, a two-minute abstention rate above 50 percent with at least
five completed outcomes, or any open gap must persist 30 seconds to fire.
Review firing and recovery against the controlled development receipt.

## CDKE API autoscaling in GKE

Install the official KEDA chart 2.21.0 in namespace keda with watchNamespace
set to cdke. Check that the cluster has no unrelated external metrics API
provider first. The tested CDKE GKE version is Kubernetes 1.36.

    helm upgrade --install cdke-keda keda --repo https://kedacore.github.io/charts --version 2.21.0 --namespace keda --create-namespace --set watchNamespace=cdke --atomic --wait

After the external metrics API is available and Prometheus is healthy,
enable autoscaling on the existing CDKE Helm release.

    helm upgrade cdke helm/charts/cdke --namespace cdke --reset-then-reuse-values --set api.autoscaling.enabled=true --atomic --wait

The ScaledObject watches the sum of in-flight requests on healthy API scrape
targets. The target is two requests per API replica with a minimum of one and
maximum of three. The scale-down stabilization window is 60 seconds. Each
scale-up step adds at most one API replica per 15 seconds. A missing
Prometheus result remains a metric error. The OIDC rollout retains the Helm
release values. The gateway admission limits remain set by the on-premises
deployment.

Run loadtest/cdke/inflight.py from the CDKE environment with an approved
answerable development row on standard input. It offers four concurrent
requests for 95 seconds and writes only aggregate timing and outcome
evidence. Capture related HPA events, ready replicas and Prometheus readings
before, during and after the probe. The separate fixed-capacity test uses
the autoscaling-disabled chart profile and restores the enabled profile
after its controlled measurements.

## Fixed-capacity verification

DEI-14 uses loadtest/cdke/k6.js and loadtest/cdke/k6-job.yaml. Run the job
inside the cdke namespace against the private Service. Use the sealed
development dataset to select a cited v1 case. Mount that one input in a
temporary Secret and keep it outside source control. Use the same input
and calibrated Qwen gateway settings for every cell.

Capture the effective settings using helm get values with the --all flag and
suspend the ScaledObject
for the measurement window. Confirm that the HPA is absent. At each fixed
replica count, check the number of ready, available and updated API pods
before starting a job and until it finishes. Run 1, 2, 5 and 10 requests
per batch with three batches per cell. Deployment drift invalidates that
cell.

Keep the k6 classification data, gateway metric deltas and actual ready
replica counts. Pass the complete sanitized array on standard input to
python -B loadtest/cdke/matrix.py. It rejects incomplete matrices and
reports successful throughput and latency separately from API and
gateway rejections, queue and client deadlines, and infrastructure
unavailability.

Use a finalization step to restore the captured Helm settings and verify
the ScaledObject again. Remove only the temporary jobs, script ConfigMap
and fixture Secret created for this rehearsal.

### Prediction transactions

Prediction uses a single 60-second consumer deadline, including the
synchronous PostgreSQL commit acknowledgement. The operational path
reserves 250 milliseconds before submitting COMMIT. The API reads the
PostgreSQL clock to derive a conservative cutoff. The driver submits
the clock check and COMMIT in the same message so PostgreSQL rejects a
submission that arrives after that cutoff.

A deadline before commit admission or a known PostgreSQL rejection
returns HTTP 503 with backend_unavailable. If the commit may have been
submitted and the API runs out of time or loses the acknowledgement,
the response is HTTP 503 with persistence_outcome_unknown and the
original X-Request-ID. A normal prediction returns success after the
database acknowledges the commit.

For reconciliation, use the existing PostgreSQL operator access and
look up the exact request ID in request_events. This includes the
source-failure event when CDKE has already verified a genuine gap.
A missing event while PostgreSQL may still be finishing leaves the
outcome unresolved. Use a distinct request ID per attempt. An operational
request that reuses an already committed ID returns HTTP 400 with
invalid_request_id and rolls back its provisional writes. The previous
event retains its original correlation.

When PostgreSQL has already acknowledged a commit within the budget,
the handler can return the known outcome while the worker finishes
post-commit logging or local cleanup.
[PostgreSQL simple query flow](https://www.postgresql.org/docs/16/protocol-flow.html) and
[Psycopg client-side binding](https://www.psycopg.org/psycopg3/docs/advanced/cursors.html#client-side-binding-cursors).

## Frozen evaluation and restricted custody

The DEI-9 freeze records the original DEI-36 rubric digest, runtime runner
digest, registered seed and the two agent judge identities. The development
pilot is the only source for rubric calibration. Verify the development and
final split bytes against the original seal, including their disjointness.
Keep final queries, expected answers, unmasked responses and judge reasons
in restricted operator storage.

Check the original seal and both splits locally with
`python -B services/cdke/evaluation/run_cell.py <sealed-directory> --check-only`.
The restricted directory contains the original seal.json, development.json
and final.json. To launch the approved runner supply --model, --kubeconfig,
--context, --runtime-receipt and --output-directory. The runtime receipt
records the operator-verified model, driver, GPU and deployed image identities.
The launcher sends the verified minimal projection over stdin into the running
GKE API pod. The in-pod entry point and the measurement function both
verify the registered projection. The guarded runner binds each corpus
to its own database role and rejects direct CLI invocation. The historical
engine bytes remain in the evaluation commit's Git object. Its original
digest in freeze.json continues to identify the archived run.
Gateway discovery and database outages invalidate affected cells. When
discovery or the index probe never completed, metadata records the missing
observation. Aggregation joins valid measurements to the sealed truth by
case ID before calculating retrieval metrics. Reuse the original final
file as sealed-final.private.json in the output directory for masking and
aggregation. Existing cell receipts are write-once. Use both frozen corpus versions for the
active model before switching to the next approved 4-bit profile on the
RTX 5090. Reconcile the protected gateway identity and its image, driver,
context and weights on each change. The dedicated Docker connector resolves
generation-edge on its existing private bridge. After recreating a gateway
container, verify the alias is attached to that bridge before testing the
protected hostname. Restore the initial model and the same alias after the
last cell. The runner pins read-only evaluation, compares backed index
identities and gap and event counts, and records evidence fingerprints
under both tokenizers. A confirmed infrastructure outage or an essential
prompt overflow invalidates the affected cell.

After masked scoring in two separate contexts, use
services/cdke/evaluation/finish.py to generate the sanitized summary and
per-cell metadata. A matrix with no scorable responses archives four
dispositions with no agreement or ranking. The archive includes one configuration object, the
sanitized evaluation summary and four metadata objects. The Kubernetes
archive job uses cdke-evaluation-writer and cdke-evaluation-reader
separately. The create-only precondition is generation zero, and the
independent reader verifies exact bytes, generation and checksum.
