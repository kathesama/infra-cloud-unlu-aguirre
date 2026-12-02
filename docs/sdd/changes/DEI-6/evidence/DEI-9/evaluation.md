# DEI-9 frozen evaluation evidence

## Development pilot and freeze

Verified the original DEI-36 development split before exercising the
deployed API. The pilot used twelve blinded answers or abstentions from
GKE: eight selections across the two corpus versions for four answerable
development questions, and four absent development examples in v1.
Each judge saw the archived ordinal rubric and the same 12 cases in the
registered randomized order, without model and corpus labels.

The first round produced 12 complete pairs, quadratic-weighted Cohen
kappa of 1.00 and zero dimension disagreements. The threshold was 0.61
and the registered limit was three rounds. The primary judge was OpenAI
gpt-6.2-astra and the independent judge was OpenAI gpt-5.6-sol, in separate
contexts. The two retained score sets and rationales remain in restricted
operator custody. Grading was agent-performed.

The judge instructions, rubric, identities, retrieval policy, scoring
logic and seed were frozen. The GKE runner identity was recorded before
opening the final input. Verified the original byte-level seals and
24/25 split membership, 16/8 and 20/5 answerability counts, and zero
exact-title overlap. No final examples were used for tuning.

## Final cells and outcome counts

Ran the four frozen cells from GKE on the RTX 5090 with vLLM 0.32.0,
NVIDIA driver 617.14, identical prompt and retrieval, and fallback off.
The two 4-bit weight formats are AWQ and GPTQ. The comparison covers
two served profiles with different weight formats. Observed differences
may reflect the model, the quantization method or both. The initial Gemma transition failed before a cell began
because recreating the Docker gateway removed the private connector alias.
Reattached that existing alias after each recreation and verified the
protected route before evaluating. The original Qwen profile was restored.

| Model | Corpus | Disposition | Cited answers | Correct abstentions / 5 | Abstentions on answerable inputs | Output errors | Answered p50 (s) | Primary rubric | Independent rubric |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3 14B AWQ | v0 | valid | 0 | 5 | 20 | 0 | N/A | 0.800 | 0.800 |
| Qwen3 14B AWQ | v1 | valid | 17 | 5 | 0 | 3 | 2.366 | 4.000 | 4.000 |
| Gemma 3 12B GPTQ | v0 | valid | 0 | 5 | 20 | 0 | N/A | 0.800 | 0.800 |
| Gemma 3 12B GPTQ | v1 | valid | 20 | 5 | 0 | 0 | 3.017 | 3.960 | 3.960 |


The runner checked the assigned index contents before and after each cell
and checked that final requests did not add gap or request-event rows.
Per-question ranks and evidence hashes were compared across the two
models for each valid corpus pair. The targeted Qwen v1 log check
confirmed all three typed model-output errors occurred after gateway
generation completed, at the consumer output validation boundary. The
errors remained in the denominator of 25 attempts and yielded no response
for the rubric.

## Retrieval and blinded grading

Ranks use the first returned record for the expected dataset ID. The
denominator is the 20 answerable held-out items. Correlation and the
frozen sufficiency decision are tracked separately from retrieval hits.

| Corpus | Hit@1 | Hit@5 | Hit@10 | Hit@20 | MRR |
|---|---:|---:|---:|---:|---:|
| v0 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| v1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |

Both independent agent contexts scored all 97
valid responses. Final quadratic-weighted Cohen kappa was 1.000
against the threshold of 0.61. There were 0
case-level dimension disagreements. Both score sets, all dimension
rationales and every disagreement were retained in restricted custody.
The rubric means are conditional on a valid response. Grading was
agent-performed.



## Versioned Cloud Storage archive

Uploaded one configuration snapshot, the sanitized aggregate results and
one metadata.json per model/corpus cell through the dedicated GKE writer
identity. The create-only duplicate check returned HTTP 412. A separate
reader identity retrieved every object's exact generation and bytes and
matched the SHA-256 and CRC32C receipts. No sealed questions, expected
answers, request bodies, response bodies, judge rationales or credentials
were archived.

| Logical object | GCS generation | CRC32C |
|---|---:|---|
| configurations/freeze-b9c916a3850e/configuration.json | 1796174303472086 | I504PQ== |
| runs/freeze-b9c916a3850e/dei9-20261202T011742Z/gemma-3-12b-gptq-4b-128g/v0/metadata.json | 1796174303561512 | ADM/DQ== |
| runs/freeze-b9c916a3850e/dei9-20261202T011742Z/gemma-3-12b-gptq-4b-128g/v1/metadata.json | 1796174303677635 | tV5Yhg== |
| runs/freeze-b9c916a3850e/dei9-20261202T011742Z/qwen3-14b-awq/v0/metadata.json | 1796174303782903 | pmxuGA== |
| runs/freeze-b9c916a3850e/dei9-20261202T011742Z/qwen3-14b-awq/v1/metadata.json | 1796174303904744 | bOPYkQ== |
| runs/freeze-b9c916a3850e/dei9-20261202T011742Z/results.json | 1796174304000420 | l92SEQ== |
