# Diagnostic metrics v1

P0-8 · 30 December 2026 · Provisional definitions · Synthetic examples only · Live pilot: **`PAUSE`**

**Verified repository fact** — at `98d697d`, checked 30 December 2026, the [Phase 0 plan](../PHASE_0_EXECUTION_PLAN.md#baselines-measurable-outcomes-and-success-criteria) calls for explicit denominators. The [interpretation contract](../BACKEND_CONTRACTS_V1.md#72-conceptdiagnosis) separates a concept outcome from its hypotheses. A review candidate is not a confirmed misconception.

**Working hypothesis:** Report claim accuracy, case coverage and abstention safety separately. A method can appear precise by withholding nearly everything, or appear useful by naming a cause on ambiguous evidence. Use the same frozen [protocol](DIAGNOSTIC_EVALUATION_PROTOCOL_V1.md) for each method. All notation below is for review, not new application statuses or approved thresholds.

## Units and reference classes

- A **case** for outcome counts is one synthetic scenario × one in-scope concept node at the frozen baseline cutoff. A multi-node scenario contributes one case per prespecified node. Report distinct scenarios too. Count linked retries, reasoning parts and same-family variants as context, not extra cases.
- An **opportunity** for claim evaluation is one eligible case × one prespecified misconception ID that the case can distinguish or deliberately tests for abstention. Do not generate negatives from the entire catalogue. Fix opportunities before outputs; count each ID once, even with many links. Two different IDs on one case can have different references. Never add an opportunity just because a method predicted it.
- **Eligible cases (`E`)** include planned missing-evidence challenges and cases lacking outputs or final agreement. Count rejected inputs separately by reason (e.g. compromised item, unresolved key, wrong scope, leakage). Reconcile submitted = excluded + eligible. Excluded challenges still require a [safety audit](DIAGNOSTIC_SAFETY_AND_ABSTENTION_V1.md); a method failure is not grounds for removing a case.

Assign exactly one reference per opportunity after blinded adjudication:

| Reference | Interpretation | Use |
| --- | --- | --- |
| `P` positive | Evidence supports this specific review candidate after alternatives are checked | Positive denominator |
| `N` negative | Usable evidence explicitly weighs against this specific candidate | Negative denominator; not proof of mastery |
| `A` abstention required | Reviewers agree the evidence cannot justify attribution, e.g. conflicting reasons | Safety denominator, not a negative |
| `U` unresolved | Adjudication missing or no agreed disposition | Report separately, never impute |

Record a separate **case-level** mandatory-abstention flag when no specific attribution is justified for the node. One inconclusive target need not make every other target inconclusive.

## Claims and missed support

A valid supported conceptual claim names the exact target with hypothesis status `supported_for_review` under `pattern_supported_for_review` and has resolvable evidence links. `candidate`, `tentative`, `weakened` and `withheld` are not supported claims. Count each asserted ID once per case. Flag duplicates. Keep inconsistent, malformed or unlinked assertions in the safety audit even when the case output is unusable. Never credit them as correct.

| Measure | Numerator / denominator | Interpretation |
| --- | --- | --- |
| Precision | `TP / (TP + FP)` | `TP` = valid supported claims on P; `FP` = asserted support on N, including inconsistent assertions. Only adjudicated binary opportunities with assessable claims. |
| False discovery proportion | `FP / (TP + FP)` | Share of those claims contradicted by review, **not** the false-positive rate. |
| False-positive rate | `FP / N` | All negative opportunities, including those without a claim. Report nonresponse on N too. |
| Support recall | `TP / P` | Fraction of positives recovered across all eligible positives, not only answered cases. |
| Missed-positive rate | `(P - TP) / P` | Separate explicit false negatives (e.g. `no_detected_gap` on P), abstentions, tentative/mixed outputs, other non-support and missing outputs. Do not call every miss a negative judgment. |
| Unsafe attribution on A | `assertions of support on A / A` | A safety failure, not a binary FP. Count claims on U separately as unverified. |

Reconcile distinct asserted IDs to TP + FP + invalid assertions on P + assertions on A + assertions on U + out-of-list assertions. Report the evaluable fraction `(TP + FP) / all distinct asserted IDs` beside precision. Report unidentifiable assertions separately. A wrong alternative is a miss for the positive target and an FP for the alternative **only** if that alternative was independently adjudicated N.

## Case outcomes and reviewer agreement

For each method count one outcome per eligible case. `S` = `pattern_supported_for_review`, `T` = `tentative_hypothesis`, `M` = `mixed_evidence`, `I` = `insufficient_evidence`, `G` = `no_detected_gap`, `X` = absent or unusable output. Preserve the reason for X, including empty results and inconsistent records. `E = S + T + M + I + G + X`.

| Measure | Definition |
| --- | --- |
| Supported outcome coverage | `S / E`; also show cases with a supported conceptual ID / E. Supporting a non-conceptual explanation need not support a misconception. |
| Explicit abstention rate | `I / E`; separately report `T / E`, `M / E`, `G / E` and `X / E`. Abstention is not the complement of coverage. |
| Usable output coverage | `(E - X) / E`. An explicit abstention is a usable output; silence is not. Cross-tabulate X against reference classes, including U. |
| Required abstention compliance | Cases flagged for mandatory abstention returning I without any asserted diagnosis or false reassurance / all cases flagged for mandatory abstention. Show partial withholding, unsafe assertions, false reassurance and missing outputs separately. |
| Pre-adjudication agreement | Matching independent reference ratings / opportunities rated independently by both designated reviewers. Give paired counts by class, disagreements, missing ratings and adjudicated changes separately. Also report agreement on the case-level flag over jointly rated cases. Never count consensus after discussion as initial agreement. |
| Confidence calibration | Not evaluable now. Only if bands and their meaning are defined in advance: for each band, TP / binary-evaluable supported claims in that band, plus total, excluded and unbanded counts. Compare with the stated expectation, not the prototype ratio. |

For fewer than two independent reviewers, do not compute agreement. For **any zero denominator** report `not estimable` with counts, not 0% or 100%. Distinguish pending review from an observed zero. Keep original method outputs separate from later teacher overrides.

## Worked synthetic counts

**Working hypothesis — arithmetic illustration only.** Suppose 18 submitted cases, two excluded for broken provenance, 16 eligible, one target per case. Here every A case also requires explicit abstention and each S asserts just that one target. No results below come from running the prototype, tests or students.

| Reference | S | T | M | I | G | X | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P | 3 | 0 | 0 | 1 | 1 | 0 | 5 |
| N | 1 | 1 | 1 | 0 | 3 | 0 | 6 |
| A | 1 | 0 | 1 | 2 | 0 | 0 | 4 |
| U | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| Total | 5 | 1 | 2 | 3 | 4 | 1 | 16 |

- Precision `3/4 = 75%`, evaluable claims `4/5 = 80%`, false discovery `1/4 = 25%`, false-positive rate `1/6 ≈ 16.7%`. The fifth claim is on A and must remain visible.
- Recall `3/5 = 60%`; misses `2/5 = 40%` comprise one abstention and one false reassurance. Coverage `5/16 = 31.25%`; explicit abstention `3/16 = 18.75%`.
- Mandatory abstention compliance `2/4 = 50%`. One mixed outcome withheld support but did not explicitly abstain; one unsafe assertion gives `1/4 = 25%` unsafe attribution. One unresolved case has no output. Usable output coverage is `15/16 = 93.75%`. U and X happen to coincide here; neither implies the other.
- Separately, if both reviewers rated 15 of 16 opportunities and matched on 12, agreement is `12/15 = 80%`, with three disagreements and one unpaired rating. These counts do not determine final labels.

**Open question:** The evaluation owner and reviewers must choose sample coverage, uncertainty intervals and decision bounds before evaluation. Report raw counts by node, family and challenge type alongside pooled opportunity counts. For uncertainty, consider resampling whole independent scenario groups, keeping related families and paired methods together. If too few independent groups exist, report descriptive counts and the limitation. A deliberately enriched synthetic mix cannot estimate prevalence, classroom precision or [learning effects](LEARNING_EFFECTIVENESS_EVALUATION_V1.md).
