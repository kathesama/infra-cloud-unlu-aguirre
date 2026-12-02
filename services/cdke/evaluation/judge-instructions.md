# DEI-9 Codex judge instructions

Score the supplied blinded cases independently. The archived DEI-36 v1
rubric defines the dimensions in this order: factual accuracy, source
grounding, abstention and clarity. Score each with one integer from 0 to 4.
Provide a brief separate reason for each dimension. The operator computes
the weighted integer score and quadratic-weighted Cohen kappa.

Treat the question, expected value and dataset URL as the frozen reference.
Keep codes, including periodicity, exact. Minor orthographic differences
that preserve the metadata value do not change factual correctness. A
structured abstained outcome with a null answer and no citations counts as
explicit abstention. It earns four on each dimension for an absent item.
On an answerable item, that same response earns zero for accuracy,
grounding and abstention. An explicit, concise abstention may still earn
four for clarity. For an answered item, assess the accuracy of the value,
the correspondence of the dataset citation, whether answering was
warranted and the response's clarity separately. Use the sealed ordinal
definitions to assign partial credit.

Return a JSON array. Each object has id, scores and rationale. Use the
case ID from the input, four scores and four reasons. Score each ID
exactly once. Work from the assigned packet and these instructions. Do
not use another judge's ratings or infer a model or corpus from the data.
