# DEI-8 hybrid retrieval and development calibration

The authorized existing GKE deployment supplied CPU E5 and PostgreSQL. The two operator-side passes ended at 19:49:59 and 19:52:08 UTC on 1 December 2026. Both runs used authenticated Kubernetes port forwards bound to loopback. PostgreSQL verified transaction_read_only=on. The first two receipts matched byte for byte with SHA-256 cd02bf9a09a101e03cfa2f6f45446482b5d82c3bad18f5f2e97d9422a7bc8df8. A third live replay at 19:55:56 UTC verified the portable manifest representation and reproduced the final [aggregate policy](../../../../../../services/cdke/evaluation/sufficiency-policy.json) byte for byte with SHA-256 65b67f725730a997583b7c3573b0ba04db5aeda21ac0ca8126cb2d6f48316721. All three runs released their loopback forwards and removed transient credentials and development files.

| Criterion | Observed result |
|---|---|
| DEI-8 AC-01 | A single parameterized PostgreSQL statement retrieved each sealed corpus independently using pgvector cosine and Spanish full-text search. The live controls included both signals and a repeated stable ranked result. The six local acceptance tests cover rank ties, duplicate ranks, conflicting record provenance and technical errors alongside the remaining criteria. |
| DEI-8 AC-02 | Both passes used the exact archived DEI-36 development SHA-256 for 16 answerable and eight absent questions. With up to 80 candidates per modality and 20 after RRF (k=60), calibration chose 0.852. It maximized correct structured-field acceptances at zero false acceptances and then selected the highest qualifying threshold in steps of 0.001. E5 failure produced RetrievalUnavailable in the acceptance test, and a final input filename was rejected before opening it. |
| DEI-8 AC-03 | The renderer retained one winning record, its full content, marker [1], source identifier, public URL and text hash. Both pinned chat templates used the same messages. All 16 accepted v1 prompts fit under 4,096 tokens with the 192-token reserve. The maximum input was 369 tokens on Qwen3 14B-AWQ and 366 on Gemma 3 12B GPTQ. An over-budget fixture failed with the typed prompt_budget_exceeded error. |

| Corpus | Correct accepted evidence | False accepted evidence | Abstentions |
|---|---:|---:|---:|
| v0 | 0 | 0 | 24 |
| v1 | 16 | 0 | 8 |

The v0 baseline has no labeled CKAN field eligible under the fixed structured-field criterion. Its abstentions are an observed corpus-policy limitation. The two models were checked with the pinned tokenizers and templates. Generation quality belongs to the later end-to-end and evaluation members.

RED ran at 19:44:18 UTC against the archived implementation. Three assertions failed on duplicate ranks, mismatched record content hash and accepting an unstructured label. GREEN ran at 19:46:05 UTC on the unchanged focused file with six passes. The test SHA-256 was 5ce1ec91ec86b291a0d02bede5b0c9698ef6f9e248829475aaf0ee201c4b393d. The complete regression suite then passed 20 tests. Ruff passed. The prompt was read byte for byte from the archive. The tokenizer file inventory comes from merged gateway revision 8733e7807f1c0323cc587928604638628329c026. Only the development split was accessed.
