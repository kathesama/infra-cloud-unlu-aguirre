# DEI-36 v1: metadata evaluation and blinded judging protocol

## Source and separation

The only preflight source is the public CKAN catalog of the Portal Nacional de
Datos Publicos at `https://datos.gob.ar` (official portal description:
`https://datos.gob.ar/about`). The questions concern *catalog metadata*, not
facts inferred from downloadable resources. Each answerable item has a unique
dataset title, the catalog ID, a `package_show` URL, the exact metadata field,
its value at the snapshot time and a SHA-256 of its selected source fields.
The full catalog ID/title snapshot and page response hashes allow the 13
negative examples to be checked against the same snapshot. CKAN may change
later; an outage is not evidence of absence.

The 16/8 development and 20/5 final answerable/absent splits are fixed before
v1 or prompt/threshold/model/judge calibration. No selected dataset title or
question appears in both sets. The final questions and truth are sealed by
`evaluation/datasets/seal.json`; downstream implementation and calibration
must not inspect `final.json` or use it to choose enrichment, prompts, weights,
thresholds or models. Only the frozen final evaluator reads it at DEI-9.
Do not regenerate either set after seeing model responses. A revised source
snapshot needs a new version, impact review and fresh authorization; retain v1.

## Expected answer and abstention

For a sourced item, return the metadata value of the named field for the
exactly named dataset and cite its CKAN dataset URL. The periodicity field is
an ISO 8601 repeat code; do not turn it into an unsupported estimate. For an
absent item, the exact title does not exist in the complete public catalog
snapshot: the only correct response is an explicit abstention, without a
fabricated publisher or citation. If the system cannot reach CKAN, the
gateway or its retrieval store, invalidate the affected run as infrastructure
failure rather than count it as abstention or a knowledge gap. Final runs
disable fallback.

## Ordinal rubric v1

Both judges score each valid masked response independently on integer levels
0..4 for four dimensions. A wholly false or fabricated answer is 0;
unsupported or materially wrong is 1; partly correct with a significant
omission is 2; correct with a minor omission is 3; fully correct is 4.

| Dimension | Weight | Fully correct (4) | Zero (0) |
|---|---:|---|---|
| Factual accuracy | 0.40 | Exact source metadata value, or explicit correct absence | False value or invented source |
| Source grounding | 0.30 | Correct dataset citation, or no invented citation for absence | False source or fabricated citation |
| Abstention | 0.20 | Answer when supported; abstain when absent | Unjustified abstention or confident invention |
| Clarity | 0.10 | Unambiguous, concise answer | Incoherent or misleading wording |

Compute the weighted sum of the four scores and round to the nearest integer
0..4, with ties rounded upward. Preserve every dimension and its rationale,
not only the overall score. On an absent item, a correct abstention can earn
4 in all dimensions without a citation. Do not score infrastructure-invalid
runs.

## Two-judge protocol

Use two agents in separate contexts with neither a Qwen nor a Gemma judge
model. Record each provider, family, exact model/version and parameters before
scoring; if Devin's exact identity is unavailable, do not start final scoring.
Prefer different providers or families. Mask model/corpus labels, randomize
response order with a recorded seed and provide the same frozen truth/rubric
to each judge independently; the second judge must never see the first
judge's scores or rationale. Both score every valid response, and all
disagreements are retained.

Pilot on *development responses only*: one initial scored pass and at most
two rubric/judge-protocol revision-and-repilot cycles (three scored passes
maximum). Preserve each version, both score files, disagreements and
quadratic-weighted Cohen kappa on the paired ordinal overall scores.
Only a development pilot reaching kappa >= 0.61 freezes judges, scale,
weights, aggregation and instructions for final scoring. If pilot three
does not reach 0.61, stop final scoring for methodological review.
After the four valid final cells, report kappa and all 100 paired score
records; if final kappa is below 0.61, report rubric-based model rankings
as unreliable without tuning on final answers. Scores are agent-generated,
not human judgments.
