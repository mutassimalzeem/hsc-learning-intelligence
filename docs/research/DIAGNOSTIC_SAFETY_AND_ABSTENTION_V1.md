# Diagnostic safety and abstention v1

P0-8 · 30 December 2026 · Provisional research proposal · Synthetic examples only · Live pilot: **`PAUSE`**

**Verified repository fact** — checked at `98d697d` on 30 December 2026: The [taxonomy](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) treats error categories as potentially coexisting, missing answers as missing evidence rather than errors, and unresolved alternatives as grounds for `insufficient_evidence`. It assigns no numerical confidence weights. The [assessment blueprint](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md#4-assessment-design-principles) separates response, score, hypothesis, confidence, mastery, intervention and outcome. The [interpretation records](../../backend/app/domain/diagnostic_interpretation.py) represent supplied judgments, not validated inference.

**Working hypothesis:** A conservative system should make no learner-level causal claim on ambiguous evidence, expose what was checked and what remains unknown, and route uncertainty to a safe next step. An abstention is not a failed test or an assertion that a learner has no gap. None of these recommendations is an implemented control, an approved procedure or authorization for student use.

## Threat model: how a plausible result can mislead

| Failure mode | Risk | Required evaluation check |
| --- | --- | --- |
| A mapped wrong option becomes a named misconception | Mislabeling, stigma, unnecessary or harmful repair | Single wrong answer without reasoning or an independent contrast must not support a diagnosis (`SDB-MEC-01`). Include as a mandatory-abstention challenge. |
| Correct choice hides incompatible reasoning | False reassurance or premature mastery language | Retain both response parts; do not report mastery or `no_detected_gap` (`SDB-MEC-02`). |
| A numerical, language or diagram error becomes a conceptual label | Inappropriate intervention and concealed access barriers | Check the physical reasoning apart from calculation and units (`SDB-MEC-03`–`04`). Probe prerequisites, neutral rewording and equivalent representations (`05`–`07`). If competing beliefs predict the same answer, request a contrast that separates them (`08`). |
| Same family, repeated prompt or repaired retry is counted as independent support | Inflated certainty and a misleading result | Cluster dependent items and translations by family; repeat evidence is context, not extra independent cases (`SDB-MEC-09`). |
| Counterevidence, guessing, skipped work or a bad item is silently discarded | A weak or invalid claim looks strong | Preserve contradiction, uncertainty, missingness, item validity, and exact version; quarantine unreviewed keys (`SDB-MEC-10`–`11`). |
| Correct repair is treated as proof that the original diagnosis was right or mastery is durable | Unsupported causal story; apparent progress substitutes for retention | Separate partitions; use unfamiliar uncued transfer and a separately timed delayed check. Neither confirms the original diagnosis nor proves mastery (`SDB-MEC-12`). |
| A score, percentage, confidence band or polished message exceeds its evidence | False precision and undue trust | Report the opportunity and denominator; no prototype ratio or arbitrary threshold is learner-facing confidence. Confidence bands and mastery semantics remain unresolved. |

The [published scenarios](SYNTHETIC_DIAGNOSTIC_BENCHMARK_V1.md#8-twelve-synthetic-benchmark-cases) illustrate risks, not measured incidents or passed tests. They are development examples, not a blinded teacher-adjudicated holdout. Some option mappings remain unresolved.

## When to abstain, narrow or defer

Apply [the versioned taxonomy and rubric](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) before any proposed claim. Use `insufficient_evidence` rather than unique conceptual attribution when a relevant condition holds:

- A single selected answer lacks corroboration. Require multiple distinct reviewed pre-repair sources, interpretable reasoning and meaningful contrasts before supporting a specific claim. Mere repetition is not corroboration.
- Selection and explanation disagree; multiple causes remain plausible; a well-explained counterexample materially conflicts; or guessing/uncertainty prevents interpretation.
- A relevant failed or unverified prerequisite could explain the error, wording is unclear, a representation is misread, or the item, key or version mapping is invalid or unresolved. Investigate that narrower condition. Check for a one-off execution slip before attributing a stable pattern.
- Only skipped, timed-out, blank, irrelevant, unsupported, unknown-version or duplicate-family evidence exists. Preserve each state distinctly. A missing key is not a skip; a skip is not wrong; no output is not evidence of success.
- The target is outside the reviewed scope, a response was exposed to hints or repair, or the stage/exposure cannot be established. Keep post-intervention observations out of a baseline interpretation.
- A privacy, permission, data-integrity or reviewer conflict makes the case unsafe or untrustworthy to use. Restrict access and send it through the approved review path; do not attempt a fallback diagnosis.

Abstention may state what is unknown and request a reviewed distinguishing follow-up. If usable evidence weighs against a particular hypothesis, a reviewer may mark that hypothesis weakened; this still does not establish global mastery or prove there is no other gap. **`no_detected_gap` means only that a gap was not detected for the tested concept with usable contrasts.** It is not synonymous with abstention, mastery, learning or competence across topics.

### Plain-language limits

Until suitable language and content are reviewed, treat these as writing proposals, not approved student copy:

- Prefer: “These answers don’t tell us yet why the results differ. Can you show how you converted the units?” Use only a reviewed follow-up relevant to the task.
- Avoid: “You have misconception X,” “You failed,” “You mastered this,” or a diagnosis stated as the learner’s stable trait.
- For an authorized teacher review only, identify the bounded node, item versions, evidence, counterevidence, alternatives, exposure and uncertainty. Invite the reviewer to accept, reject, narrow, request evidence or mark unresolved. Never imply that the system's status replaces independent educator judgment.

Do not use an automated diagnostic result for grades, eligibility, ranking, discipline, access to instruction or a permanent ability label. Do not let generated language independently set answer keys, diagnose a learner or declare mastery. The [AI policy](../AI_AND_LLM_POLICY.md) and [project rules](../../RULES.md) continue to apply.

## Missingness, provenance and exposure safeguards

Record the planned case/response and exact item version, `item_family_id`, node and target, rubric and method version, assessment stage, exposure, representation, reviewer status and reason for any missing or unusable input. Preserve skipped, timed out, blank, contradictory, irrelevant, guessed, not-assessed, withheld and unresolved as distinct states. Keep raw responses, supplied scoring/judgments and interpretation distinct. Do not infer a reason for dropout or impute a missing follow-up as wrong, correct, abstention, mastery or failure.

For each count, show submitted, excluded and eligible cases with prespecified exclusion reasons; disclose missing output, unknown reference, incomplete review and missing response separately. Never exclude a false positive because its item later looks inconvenient, nor omit a difficult case after seeing system output. Quarantine compromised cases from accuracy denominators under a rule fixed in advance, but retain them for safety analysis. Preserve original independent ratings and adjudication separately; a later override must not rewrite the frozen output.

Under [contract invariants I-14 and I-15](../BACKEND_CONTRACTS_V1.md#13-invariants-for-the-test-suite), a `baseline` result requires every linked response to be at a pre-repair stage with exposure `none`, `neutral_clarification` or `prerequisite_supplied`. Disclose that exposure. A supplied prerequisite may be diagnostic context, **not** an unaided learning-score baseline. Hints, worked examples, assigned or completed repair, uncued transfer and delayed reassessment belong after intervention. They cannot rewrite a baseline result.

## Review errors and false reassurance

Use the [metric definitions](DIAGNOSTIC_METRICS_V1.md#claims-and-missed-support). For each error, compare the frozen output with the adjudicated reference, inspect the evidence links and counterevidence, and record likely cause, severity, reviewer disposition and corrective action. Preserve the original even if a reviewer overrides it. Test changes on fresh cases.

- **False positive:** On an adjudicated negative, inspect mapping, duplicate support and unchecked alternatives. Withdraw the unsupported claim from consideration; do not prescribe its repair.
- **Miss or false reassurance:** On a positive, separate an explicit `no_detected_gap` from uncertainty, abstention or no output. Audit reassuring language on ambiguous evidence too. Request a distinguishing check, not a stronger claim.
- **Mandatory abstention:** Require explicit `insufficient_evidence` without a contradictory label or reassurance. `mixed_evidence` may describe a conflict, but is not explicit abstention. A missing or malformed output is a delivery failure, not compliance. Quarantine it for technical review rather than showing a default result.

## Pause and escalation

**Working hypothesis — proposed immediate stop rule, not an implemented incident process:** Stop the affected activity on any report of coercion, ignored refusal, invalid permission, harmful or misleading feedback, unsupported consequential use, unauthorized access or disclosure, unapproved data transfer, compromised evidence or systematic false attribution. Pause the wider activity if scope or impact is unclear. Do not wait for an aggregate rate when a person could be harmed.

Quarantine the affected output and notify the evaluation owner and relevant educational, safeguarding, privacy or technical owner through an approved channel. Assess impact, correct or withdraw the item or method, and require a documented decision by the designated authority before resuming. In any separately authorized future activity, prioritize participant support and follow approved reporting, access and retention procedures. Keep personal data and incident records out of this repository. The [pilot checklist](PILOT_GO_NO_GO_CHECKLIST_V1.md) is not a live reporting channel.

The [protocol](DIAGNOSTIC_EVALUATION_PROTOCOL_V1.md#review-decisions-still-needed) proposes zero supported claims on mandatory-abstention cases and a false-positive rate no greater than 5%. These are **provisional, unapproved targets**. Pause the comparison for any mandatory-abstention violation; an aggregate rate cannot excuse even one severe unsafe claim.

**Open question:** Before evaluation, the project owner and qualified reviewers must agree on triggers, uncertainty, containment and who may authorize resumption. An undefined rate or missing adjudication leaves risk unresolved. [P0-9](../PHASE_0_EXECUTION_PLAN.md#workstreams-and-deliverables) remains a separate review. Live pilot: **`PAUSE`**.
