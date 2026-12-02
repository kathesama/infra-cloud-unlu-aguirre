# DEI-7 CKAN corpus and enrichment evidence

Codex verified the exact DEI-36 inputs and the archived CDKE source revision f9403c44176436d127f6b4afdb08d3036e380c19 on the UNLu Windows workspace. Raw metadata, development rows and materialized JSONL stayed in operator custody. The final set remained sealed.

| Criterion | Observed check |
|---|---|
| DEI-7 AC-01 | Reviewed the 1,293 source identities and files against the retained manifest. Verified canonical record and file hashes, source URL, license, source modification and retrieval time, and eligibility. Counts were 664 eligible, 629 excluded and zero fetch failures in the retained acquisition. See the [source inventory](../../../../../data/cdke-ckan-inventory.md). |
| DEI-7 AC-02 | Rebuilt each version twice using the exact approved manifests and a fresh output directory. Both runs reproduced 667 v0 and 2,659 v1 records, including the archived index SHA-256 values. An ambiguous duplicate source identity was rejected before writes and existing different artifacts were preserved. |
| DEI-7 AC-03 | The automated tests distinguished reader configuration error, outage, abstention, replay and final mode. A separate disposable PostgreSQL check confirmed two concurrent enrichment requests produced one resolved gap and one lineage-bearing delta row. Two matching outages produced one retained failure event and an open gap. A package absent from the complete catalog produced an abstention. Final mode made zero fetches or writes. |

- RED at 18:45:20 UTC on 1 December 2026. The focused test ran against archived behavior and exited 1 with two expected assertion failures. The archive accepted ambiguous source provenance and classified a reader configuration error as authoritative absence.
- GREEN at 18:48:36 UTC. The full DEI-7 test passed five cases, including the unchanged two RED assertions. Initial unchanged test SHA-256 34e9c39d460a063ba5ceeb4b29b695b62704b485ec6d217d65117eb75e22c11f. A later import-lint suppression left all assertions unchanged.
- The two passes at 18:48:36 UTC reproduced v0 index SHA-256 462a1b9ceddaf16b4b39feef7aad97b77db99bb6fa8fdf4846feff9bd68d79a7 and v1 index SHA-256 254e47a1138cf49dcf1ced202a45856f329c5b318aa8df6ed83bae52469b584e. The v1 development file matched the seal SHA-256 6410a52795b158b8c4bde9a8d9d27b914ebfe8f686bb02152b399d4f51800c6a. The transient copy was removed.
- At 18:49:18 UTC, the PostgreSQL 16 and pgvector 0.8.7 fixture ran with both versioned migrations and only a local loopback bind. The subprocess removed the disposable database after reading its final counts and lineage. The evidence comes from synthetic inputs and local persistence. DEI-66 owns real GKE embeddings and indexes.
