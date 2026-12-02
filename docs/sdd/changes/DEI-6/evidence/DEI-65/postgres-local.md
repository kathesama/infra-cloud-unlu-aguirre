# DEI-65 local PostgreSQL evidence

Observer Codex on the UNLu Windows workspace. The two SQL migrations were copied byte for byte from the approved archive f9403c44176436d127f6b4afdb08d3036e380c19. The initial schema blob is 736f4d2301f0dc7d2ac2abb8e1551e4f7cf14257 and the CDKE state blob is b3dd417e088679a4c1c14a7e63163675e0a7b37e.

| Criterion | Observed check |
|---|---|
| AC-01 | Partial. Helm 3.19.0 linted and rendered all five repository charts for both GKE and k3s. The CDKE rendered resource assertions passed for both profiles. Docker booted the pinned PostgreSQL image with UID 999, read-only root, no capabilities, no network and a file-only fixture password. Explicit migrations installed pgvector 0.8.7. GKE StatefulSet, internal service and Bound PVC remain to be observed. |
| AC-02 | Partial. The archived migration rehearsal on disposable Docker storage recreated the database container, preserved its fixtures and restored a custom-format dump into a distinct database. Source and restored schema, counts and fixture digests matched. The required GKE pod, PVC and isolated restore drill remain pending. The historical local volume was not mounted. |
| AC-03 | Covered locally. The planned pytest selector reproduced a missing schema assertion before migration transfer and passed on the unchanged test after it. Reapplying both SQL files and the snapshot fixture rows left the schema migration digests and corpus read-back unchanged. Rebuilding v1 from its fixture restored the exact versioned records and preserved v0. |

RED at 2026-12-01T18:02:26Z, exit 1 with the missing schema_migrations assertion. GREEN at 2026-12-01T18:03:40Z, exit 0 with one pass. Command python -B -m pytest services/cdke/tests/test_dei_65.py -k ac03 -q, with the cache provider disabled. Unchanged test SHA-256: 26dc062b140e689ba4992d8d2570b97933ec31d0f8e5b022c306937b5ac88a9f. The fixture uses generated text and embeddings. DEI-66 owns the real E5 rebuild.

At 2026-12-01T18:07:23Z, a second local drill used two separately initialized PostgreSQL servers on detached networks. An identical PostgreSQL system identifier was rejected before restore. The cross-instance restore preserved source schema and fixture identity and reproduced it at the target. Both containers and the private synthetic dump were removed. A fresh suite run also passed.

Final formatting removed a trailing blank line from the test after the unchanged RED and GREEN pair. Assertions were byte-identical apart from EOF whitespace. A fresh complete suite run passed. Final test SHA-256: 95248719cadefe7acfc7ee22e7a9aafd5b5c2e9923e5708ae1933a9bfd15e40a.
