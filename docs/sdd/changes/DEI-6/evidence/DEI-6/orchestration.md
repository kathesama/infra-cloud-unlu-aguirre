# DEI-6 orchestration verification

The UNLu FastAPI construction and contract were exercised locally with the exact published OpenAPI schema and synthetic generation transports. The application records verified generation identity internally and exposes the cited answer or a typed error through the public contract.

| Criterion | Observed result |
|---|---|
| DEI-6 AC-01 | Correlation is identical in the response header and body. Invalid inputs receive a typed response without echoing their payload. The committed OpenAPI matches the FastAPI factory. |
| DEI-6 AC-02 | Both pinned profile identities are derived from the merged gateway manifest. Discovery precedes generation. The consumer preserves correlation, model, runtime, digest and token usage. A marker other than the exact supplied citation fails validation. |
| DEI-6 AC-03 | The orchestration test observed retrieval, one enrichment, one indexing operation and one reevaluation. The PostgreSQL fixture verified a committed delta and cited response. Frozen mode abstained from the same empty base and kept all three table counts unchanged. |
| DEI-6 AC-04 | A synthetic Cloudflare 524 opened the breaker. The next request made zero upstream calls and a single probe recovered after the injected cooldown. After a simulated outage that followed a successful enrichment lookup, PostgreSQL showed zero new gaps, records or request events and the HTTP response was a typed 503. |

The archived correlation and error privacy assertions failed at 20:01:29 UTC on 1 December 2026. The unchanged focused test file passed all six checks at 20:03:10 UTC. The test SHA-256 was f45600b097122c8905cff36b73f4865dd661c4e3a2263ac0ba95d753722709dd. The complete CDKE suite passed 28 cases including the PostgreSQL fixture, and Ruff passed. The fixture PostgreSQL was removed. The real Cloudflare-to-GPU path follows in DEI-64.

## DEI-6 AC-04 approved synchronous deadline

A disposable PostgreSQL 16 container on local Docker used the pinned
pgvector image, the versioned migrations, a durable Docker volume and
the cdke_app role. An isolated development fixture inserted one request
event per transaction. Timing measured from submission of the guarded
commit until its acknowledgement over local TCP. The nearest-rank
percentile below is a development observation for the selected reserve.

| Concurrent sessions | Commits | p99 (ms) | Max (ms) |
|---|---|---|---|
| 1 | 80 | 3.069 | 3.069 |
| 4 | 80 | 6.497 | 6.497 |
| 8 | 80 | 4.430 | 4.430 |

The 250 ms initial reservation is a conservative setting for the measured
development path. The measurement does not establish cloud storage tail
latency. The API applies a single 60-second deadline and the existing
server-side commit cutoff. The fixture container and its anonymous volume were
removed after the measurement.

Before the change the route returned the generic infrastructure error
for unknown commit outcomes, omitted the original request ID from the
CKAN failure event, and wrote a normal result even when the remaining
time was below the approved persistence reserve. The same assertions
passed after the change. The real PostgreSQL tests cover known rejection
with no durable rows, deadline expiry while the commit response is
pending, loss of the acknowledgement after a durable commit, and
reconciliation by the request ID. The read-only evaluation and gateway
outage regression passed. These probes used synthetic fixture data.

The refreshed local suite passed 55 tests. The OpenAPI artifact matches the
app-generated schema. See the [runbook](../../../../../operations/cdke-cloud-runbook.md#prediction-transactions)
for the two HTTP 503 codes and operator reconciliation.

### Confirmed outcome and request correlation follow-up

Real PostgreSQL tests also paused the worker after commit acknowledgement.
The HTTP deadline returned the known response while the logger was still
paused. The durable event matched the original request ID. Reusing that
ID for a second write returned the existing invalid_request_id validation
error and left only the first gap and event. The corresponding CKAN
source-failure replay kept one event. These tests used synthetic requests
and do not affect the frozen evaluation receipts. The full local suite
passed 57 tests with the follow-up.
