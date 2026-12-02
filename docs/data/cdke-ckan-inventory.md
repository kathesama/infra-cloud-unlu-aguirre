# CDKE CKAN source inventory

The authorized source is the Portal Nacional de Datos Públicos of Argentina over HTTPS. The sealed DEI-36 inventory enumerated 1,293 CKAN package IDs and names. The retained baseline independently confirms 1,293 package metadata records, 664 eligible sources, 629 excluded sources and zero source read failures. The reviewed source snapshot is ckan-20261126-local-v0. Its manifest SHA-256 is 119c04506168c07db4e39e5d72e007da3b06ca4e45247a9e9d086ad7caa1b293.

| Operation | Boundary |
|---|---|
| Historical catalog inventory | GET package_search, sorted by name in two pages. The sealed catalog fixes the package ID, name and title. |
| Source lookup | GET package_show on datos.gob.ar for an exact name in the frozen catalog. It uses HTTPS with certificate verification, a 30-second socket timeout and a 16 MiB response bound. Redirects and resource downloads are outside the reader. |
| Eligibility | The package must be public and active, with a source modification time and the explicit Creative Commons Attribution 4.0 license identifier. Ambiguous or other license values are excluded, with their exclusion reason retained. |
| Failure | Network, parsing, identity and unclassified HTTP failures keep the gap open. A CKAN Not Found Error or a source absent from the frozen catalog indicates absence under this policy. |

The retained records bind the exact package ID, name, request URL, license, source update time, retrieval UTC time, exclusion decision and canonical source metadata SHA-256. The manifest binds each retained file by SHA-256. Corpus chunks carry a version-scoped ID, the source digest and the normalized content digest. These references preserve provenance back to the snapshot and source observation without exposing the raw input in Git. See [CKAN API guide](https://docs.ckan.org/en/latest/api/index.html#action-api-reference).

## Frozen versions

| Version | Evidence policy | Records |
|---|---|---:|
| v0 | Normalized dataset title and notes, with deterministic bounded chunks | 667 |
| v1 | The v0 evidence plus separate publisher, periodicity and license fields, selected from the development split and applied across the eligible catalog | 2,659 |

The v0/v1 manifests in services/cdke/corpus/manifests fix the source manifest, counts, output SHA-256 and the normalization version. v1 is bound to the 24 development records, of which 16 are answerable. The builder uses the answerability flag and allowed field type, then applies that policy across all eligible packages. The final split is reserved for DEI-9.

Run the materializer from the UNLu root with the retained snapshot directory mounted read-only and a separate private output directory.

    python -B services/cdke/scripts/materialize_corpus.py --snapshot-dir <retained-snapshot> --output-dir <private-output> --version v0
    python -B services/cdke/scripts/materialize_corpus.py --snapshot-dir <retained-snapshot> --output-dir <private-output> --version v1 --development <authorized-development.json>

The materializer checks the manifest before writing, verifies the retained metadata and freezes the JSONL content and its manifest. Replaying a version verifies byte equality. DEI-66 consumes these outputs for the E5-backed index build in GKE. Snapshot inputs and materialized JSONL files remain outside the public repository.
