# Diagnostic evaluation protocol v1

P0-8 · 30 December 2026 · Provisional research design · Live pilot: **`PAUSE`**

**Working hypothesis:** In a bounded Mechanics task, a review candidate based on contrasting explanations may be more useful than a mapped wrong answer. Test whether independent Physics reviewers can distinguish that candidate from alternatives, and whether a proposed method withholds it when they cannot. If reviewers cannot make the distinction, narrow the claim or redesign the item before comparing methods.

This is a plan for synthetic, reviewer-authored material only. No evaluation has run under this protocol. It authorizes no implementation, student-facing feedback, recruitment, student contact, real student data or deployment.

| Review question | Where to look |
| --- | --- |
| Which claims are supported, missed or wrong? | [Metric definitions and worked counts](DIAGNOSTIC_METRICS_V1.md) |
| When would even a plausible claim be unsafe? | [Safety, abstention and error review](DIAGNOSTIC_SAFETY_AND_ABSTENTION_V1.md) |
| Would targeted help improve performance on a different task? | [Separate learning comparison](LEARNING_EFFECTIVENESS_EVALUATION_V1.md) |

## What the repository establishes

**Verified repository fact** — checked against `main` at `98d697d` on 30 December 2026:

- The [curriculum review](HSC_CURRICULUM_VERIFICATION_V1.md) keeps HSC 2027 and 2028 separate. Neither cohort is selected. The [taxonomy](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) and [catalogue](../../backend/app/domain/misconceptions.py) contain 12 provisional candidates across P1–P4 and T1–T4, not verified learner beliefs.
- [Raw evidence](../../backend/app/domain/diagnostic_evidence.py) records a response, item provenance, stage and exposure. [Assessment](../../backend/app/domain/diagnostic_assessment.py) records supplied judgments about selection and reasoning separately. Matching response and item-version references does not establish that a judgment is correct.
- [Interpretation](../../backend/app/domain/diagnostic_interpretation.py) holds supplied outcomes, hypotheses, evidence links, prerequisites and next steps for one supplied partition. It does not resolve those links, derive the partition, weigh evidence, infer diagnoses or determine confidence or mastery. The [contract](../BACKEND_CONTRACTS_V1.md#7-diagnostic-result-contract) describes more than this in-memory subset. [Manual examples](../../backend/tests/test_diagnostic_interpretation.py) test representation, not validity.
- The separate [prototype](../../backend/app/domain/diagnosis.py) divides distinct question IDs supporting a mapping by distinct IDs with **any mapped evidence for that concept**, not all attempts. It skips unknown items and unmapped answers. Conflicting retries can support different mappings; distinct IDs need not be independent families. Its defaults of two questions and `0.67` are not approved thresholds or calibrated probabilities. Its [tests](../../backend/tests/test_diagnosis.py) are not teacher labels.
- The [published benchmark](SYNTHETIC_DIAGNOSTIC_BENCHMARK_V1.md) describes 12 safeguards, not a blinded test set. [Raw fixtures](../../backend/tests/test_diagnostic_evidence.py) cover `SDB-MEC-01` and `SDB-MEC-02`; `SDB-MEC-03` and `SDB-MEC-05` are partial. Four displayed selections lack verified exact-version option keys. Never borrow a key from another version or treat a missing mapping as a skipped answer.

## Freeze the comparison before seeing outputs

**Working hypothesis** — proposed order for a future independent review under [Phase 0](../PHASE_0_EXECUTION_PLAN.md#baselines-measurable-outcomes-and-success-criteria), not an approved experiment.

1. **Define scope.** List the node, exact candidate IDs, prerequisites and competing explanations each case can test. Fix the case mix, positive and negative opportunities, abstention challenges, exclusions, missing-output treatment and analysis plan before scoring. Include clear counterexamples as well as plausible support; a pack of traps alone cannot measure recall. Report gaps by node, family, language and representation rather than extrapolating.
2. **Review the material.** Qualified Physics teachers check scope, rights, scientific assumptions, wording, diagrams, keys, reasoning rubrics, distractors and diagnostic suitability against the [item specification](ASSESSMENT_ITEM_SPECIFICATION_V1.md) and [blueprint](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md). Quarantine unresolved versions. Deliberate invalid-input challenges belong in the safety audit, not the accuracy sample.
3. **Separate development and evaluation.** Use published cases and worked examples only for development. Hold back independently authored cases, including unfamiliar contrasts. Split by scenario and item family, including translations, mirror images and near duplicates. Check for overlap with rule design, prompts, training examples, repair, transfer and delayed items. Log overlaps and replace compromised cases before locking the pack.
4. **Pin the record.** Record synthetic case and response references, item ID/version/family, taxonomy, rubric and pack versions, stage, exposure, representation, order and permitted evidence cutoff. Freeze candidate method, comparator, mapping and reporting versions. Keep baseline evidence before instruction separate from every later observation, even during adjudication.
5. **Compare like with like.** On identical held-out inputs, contrast a future candidate method with a reference policy that always returns `insufficient_evidence`. This exposes the cost of never making a claim: zero supported coverage, undefined precision and missed positives. Optionally audit the mapped-answer prototype separately on a predeclared compatible subset with reviewed ID crosswalks. Report unsupported inputs and empty results; never infer a taxonomy mapping or compare unequal denominators as if paired.

## Independent annotation and adjudication

**Working hypothesis:** Use two independent qualified Physics reviewers per case, with a separate qualified adjudicator for disputes. Record qualifications, role conflicts and any exposure to development material. Use a separate practice set to clarify the rubric, not the holdout. If only one reviewer is available, disclose that limitation, retain provisional notes and do not report inter-reviewer agreement or claim independent adjudication.

1. Give reviewers the same shuffled, neutral case packets: reviewed items, key and rubric, synthetic raw choices, reasoning states, prerequisites, sequence and relevant exposure. Hide author expectations, prototype and candidate outputs, other ratings and later learning outcomes. Do not reveal a case title that gives away its intended trap.
2. Independently record item validity, selection and reasoning judgments, supporting and contradicting references, plausible alternatives, and the [reference class](DIAGNOSTIC_METRICS_V1.md#units-and-reference-classes) for each prespecified target. Record whether explicit abstention is required for the node, why, and which follow-up could distinguish alternatives. A teacher's interpretation concerns the evidence, not a person's true mental state.
3. Lock original ratings. Count pre-adjudication agreement and disagreements, including cases of insufficient evidence. Resolve disputes against the rubric while still blind to method outputs. Preserve both originals, final disposition, dissent, rationale, version, date and any override. Distinguish agreement that a case is ambiguous from failure to agree on a reference. Never force a majority label.
4. Lock the reference and compare the frozen outputs once. Report per-method counts, paired differences on common opportunities, safety exceptions and uncertainty. Investigate failures without retuning on the holdout. A changed rubric, rule or item requires a new version and fresh independent evaluation; retain the earlier result.

## Review decisions still needed

**Working hypothesis — discussion targets only, none approved.** For a future synthetic review, consider at least 80% exact pre-adjudication agreement on target ratings, at least 90% binary claim precision, at most 5% false-positive rate on negatives and 100% explicit compliance on mandatory-abstention cases (zero supported claims or false reassurance). These illustrative values prioritize avoiding misleading claims. They are not evidence cutoffs, empirical baselines, guarantees or permission to proceed. An always-abstain policy cannot pass on low error alone; review recall and coverage alongside every rate.

Propose pausing the affected comparison for any mandatory-abstention violation, leaked holdout or false-positive rate above the proposed limit. If agreement or precision falls short, first inspect disputes and narrow the target. Undefined rates, insufficient independent cases or uncertainty spanning unacceptable harm leave the question unresolved. [Immediate safety stops](DIAGNOSTIC_SAFETY_AND_ABSTENTION_V1.md#pause-and-escalation) take precedence over averages.

**Open question:** Contributors must name an evaluation owner and qualified reviewers. Before any evaluation, record dated acceptance, revision or rejection of the scope, sampling and precision requirements, minimum useful coverage and recall, uncertainty method, comparator, windows and success/stop criteria. Include evidence references, objections and the next allowed task. No targets are agreed and no results are claimed. P0-6 and P0-7 dependencies remain open; P0-9 is a separate review. The [pilot checklist](PILOT_GO_NO_GO_CHECKLIST_V1.md) still blocks live activity.
