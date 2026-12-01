# DEI-6 orchestration verification

The UNLu FastAPI construction and contract were exercised locally with the exact published OpenAPI schema and synthetic generation transports. The application records verified generation identity internally and exposes the cited answer or a typed error through the public contract.

| Criterion | Observed result |
|---|---|
| DEI-6 AC-01 | Correlation is identical in the response header and body. Invalid inputs receive a typed response without echoing their payload. The committed OpenAPI matches the FastAPI factory. |
| DEI-6 AC-02 | Both pinned profile identities are derived from the merged gateway manifest. Discovery precedes generation. The consumer preserves correlation, model, runtime, digest and token usage. A marker other than the exact supplied citation fails validation. |
| DEI-6 AC-03 | The orchestration test observed retrieval, one enrichment, one indexing operation and one reevaluation. The PostgreSQL fixture verified a committed delta and cited response. Frozen mode abstained from the same empty base and kept all three table counts unchanged. |
| DEI-6 AC-04 | A synthetic Cloudflare 524 opened the breaker. The next request made zero upstream calls and a single probe recovered after the injected cooldown. After a simulated outage that followed a successful enrichment lookup, PostgreSQL showed zero new gaps, records or request events and the HTTP response was a typed 503. |

The archived correlation and error privacy assertions failed at 20:01:29 UTC on 1 December 2026. The unchanged focused test file passed all six checks at 20:03:10 UTC. The test SHA-256 was f45600b097122c8905cff36b73f4865dd661c4e3a2263ac0ba95d753722709dd. The complete CDKE suite passed 28 cases including the PostgreSQL fixture, and Ruff passed. The fixture PostgreSQL was removed. The real Cloudflare-to-GPU path follows in DEI-64.
