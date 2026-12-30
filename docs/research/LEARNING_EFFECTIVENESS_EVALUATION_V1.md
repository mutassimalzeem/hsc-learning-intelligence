# Learning effectiveness evaluation v1

P0-8 · 30 December 2026 · Provisional research proposal · Synthetic example · Live pilot: **`PAUSE`**

**Working hypothesis:** A carefully matched, reviewed, targeted explanation plus practice may improve the student's ability to reason on a *different, uncued* item relative to an appropriate comparator. Familiar-item correction, completed practice, satisfaction and a plausible diagnostic do not establish transfer or durable learning. No intervention has been tested under this protocol.

This proposal is for designing measures and reviewer discussion; the worked data below are fictional. It authorizes no intervention, student contact, recruitment, real data collection or pilot. Diagnostic validity and learning effectiveness are distinct questions: a beneficial lesson does not validate a baseline diagnosis, and an accurate diagnostic label does not demonstrate learning.

## Separate claims and comparisons

1. **Diagnostic claim validity:** At the frozen baseline cutoff, compare prespecified target-level claims with blinded adjudication under the [diagnostic protocol](DIAGNOSTIC_EVALUATION_PROTOCOL_V1.md) and [metric definitions](DIAGNOSTIC_METRICS_V1.md). Keep reviewer agreement, errors, abstention and output coverage distinct. Do not pool post-repair responses into this reference.
2. **Short-term learning/transfer:** After an approved reviewed intervention, compare performance on an unfamiliar, independent, uncued transfer item with a baseline administered **before teaching**, and, if feasible, a contemporaneous suitable comparator. Record all planned and observed measures and reasons for absent follow-up. Without a credible comparison and suitable assignment, describe observed change only; do not claim the intervention caused it.
3. **Delayed retention:** At an educator-agreed delay, use a separately versioned, unfamiliar, uncued reassessment. Record exact elapsed time, other known instruction/exposure, attendance and response. A correct delayed response is retention evidence for that sampled task only, not global mastery. The delay is currently **unresolved** in the blueprint and must not be invented here.
4. **Feasibility and acceptability:** Record completion, accessibility, clarity and adverse feedback with their own denominators. Satisfaction is not an achievement outcome; non-completion is not evidence of low ability. Collect no additional learner fields just to complete this proposal.

## Conditions before any scored evaluation

- Select one bounded node, reviewed objective, learner-facing language, necessary prerequisites, outcome rubric and approved item-use rights. Obtain qualified Physics teacher review of the item keys and reasoning rubric, interventions and transfer/delay items. Pilot board/year and applicable cohort remain unresolved; HSC 2027 and 2028 are not interchangeable.
- Independently verify the baseline and transfer item IDs, immutable versions, option keys and families. Transfer and delayed items must not reuse a taught example, diagnostic prompt or same-family clue; check translations, diagrams, axis changes, feedback and worked examples for cue leakage. Do not borrow an option key across versions. The benchmark and incomplete exact-version mappings cannot serve as approved items.
- Freeze comparator, eligible population, allocation method, sample rationale, assignment unit, windows, follow-up reminders, analysis, missingness plan, subgroup reporting and success/stop criteria before results are seen. If assignment is by tutor/class, analyze and report that clustering; do not treat classmates or repeated attempts as independent samples. Explain selection, baseline imbalance, attrition, practice and concurrent instruction as alternatives to an intervention effect.
- If ethically and educationally appropriate after all applicable reviews, a candidate comparison is the same reviewed existing feedback/material plus assigned ordinary instruction versus that comparator plus the reviewed targeted intervention. Do not withhold needed teaching, safety support or a normal learning alternative. Randomization, if proposed, requires separate qualified and applicable approvals; it is not decided here. Otherwise use a transparent descriptive comparison and explicitly limit causal interpretation.
- Keep diagnostic-reference reviewers blinded to intervention, transfer and delay outcomes; keep outcome scoring blinded to diagnostic label and comparison arm where feasible. Pre-register when the baseline diagnostic freeze occurs and ensure held-out outcomes cannot leak into that diagnosis.

## Windows and evidence partitions

**Verified repository fact** — checked at `98d697d` on 30 December 2026: The [blueprint](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md#13-practice-repair-transfer-and-delayed-reassessment) distinguishes practice, repair, uncued transfer and delayed reassessment. The delay is unresolved. The [Phase 0 plan](../PHASE_0_EXECUTION_PLAN.md#baselines-measurable-outcomes-and-success-criteria) calls for separate denominators for completion, transfer, retention and clarity.

**Working hypothesis:** Before any outcomes, agree with educators on window start, end and late-response rules for both arms. Anchor follow-up to the scheduled end of the assigned teaching period, not successful repair completion. Record actual elapsed time and known exposure. Report early, late and unknown-time observations separately; do not substitute a scheduled date for a missing observation.

| Window / stage | Evidence allowed | What it can answer | What it cannot establish |
| --- | --- | --- | --- |
| Pre-intervention diagnostic baseline | Frozen pre-teaching diagnostic items, reasons, prerequisite/contrast checks, stages and exact exposure as observed | What a reviewer can or cannot distinguish about a bounded target before the proposed lesson | Learner truth, mastery, an unaided achievement baseline when cues or prerequisite supply are part of the probe, or future learning |
| Pre-teaching learning measure | A separate, reviewed and scored task **before** instruction, hints, supplied prerequisites or diagnostic probes that could teach the answer | Unaided starting performance on the defined rubric; disclose prior instruction | A clean comparison if the measure teaches, rehearses or shares cues with later tests |
| Guided repair / intervention | Assigned and actually seen explanation, hints, examples, practice, help, completion and deviations | Delivery, uptake and feasibility | Diagnostic evidence, uncued transfer or independent achievement merely because an item was answered during practice |
| Uncued independent transfer | A fresh, distinct-family, independently reviewed item after intervention, no help or feedback before submission | Short-term use of the target reasoning on that sampled novel task | Original diagnostic correctness, delayed retention, broad generalization or mastery |
| Delayed reassessment | A further fresh reviewed task at a pre-agreed educator-meaningful delay; record elapsed interval and intervening exposure | Retention at this observed interval for this item and rubric | A universal retention claim or durable mastery from a single item |
| Optional qualitative follow-up | Voluntary, minimally necessary, reviewed clarification under separately approved procedures | Accessibility, alternative explanations or experience | A substitute score, a diagnosis inferred from interview alone, or permission to collect/use extra data |

Under [invariant I-14](../BACKEND_CONTRACTS_V1.md#13-invariants-for-the-test-suite), `prerequisite_supplied` can qualify as pre-repair diagnostic context but **not** as an unaided learning baseline. The [benchmark](SYNTHETIC_DIAGNOSTIC_BENCHMARK_V1.md#5-baseline-evidence-versus-post-intervention-evidence) lists transfer and delay under exposure; [contract C5](../BACKEND_CONTRACTS_V1.md#14-source-conflicts-and-decisions) treats them as stages. Preserve raw values and verify the version mapping. Keep `baseline` and `post_intervention` evidence separate.

## Outcomes, denominators and missing follow-up

**Working hypothesis — definitions to pre-register:** A scored outcome is correct only under a reviewed rubric with provenance and version. Choose one primary outcome (e.g. the predeclared reasoning rubric on an eligible independent-transfer task); list secondary selection, explanation, completion and clarity outcomes separately. Define partial credit and unknown/incomplete scoring before results. Do not count subscores, retries, attempts or item parts as independent participants.

For each arm, time window, prespecified node and item family, report counts, numerator, denominator and reasons for exclusions. Report any zero denominator as `not estimable`, never as zero performance.

- **Repair completion:** reviewed interventions completed by the deadline / eligible interventions assigned. Define required steps up front; exclude transfer and delayed tests from the completion rule. Show not started, partial, late and unknown delivery separately. Completion is not a scored learning outcome.
- **Usability and clarity:** participants completing the predefined task / eligible participants assigned that task. For a predefined clarity question, show usable responses / participants invited and responses meeting the clarity criterion / usable responses. Record accessibility barriers and adverse reports separately; do not wait for a survey response to act on a safety concern.
- **Outcome-observation rate:** participants with a scorable scheduled response / all eligible assigned participants; also split refused, absent, incomplete, inaccessible, technical loss, withdrawal and pending where safely recorded and applicable. Do not infer why a person is missing.
- **Correctness among observed:** correct eligible scored responses / eligible *observed and scorable* responses. This conditional fraction is **not** a cohort-wide success rate. Show nonresponse next to it.
- **Assigned-cohort yield:** participants observed correct / all eligible assigned participants. Treat missing as not observed, never as incorrect; label the measure as a lower-bound descriptive yield, not an estimate of unobserved performance. Report correct, incorrect, not-observed and not-scorable counts independently.
- **Change:** for participants observed at both the pre-teaching measure and follow-up, report paired count, paired score change and distribution under the prespecified rubric. Also show all eligible participants and each missing window. A complete-case change does not recover outcomes for those without follow-up and is vulnerable to attrition bias.
- **Arm contrast, if justified:** report the frozen between-arm difference on the primary transfer outcome with denominators, allocation, assignment unit, uncertainty and design limitations. A difference in the available cases is not automatically a causal effect. Record deviations and prespecified sensitivity bounds for plausible missing outcomes only as analyses, not replacements for observed data. If conclusions depend on unverified missing outcomes, state that effectiveness is unresolved.
- **Delayed retention:** repeat outcome-observation and correctness denominators at the exact pre-agreed delay. Report interim exposure and follow-up loss. Never treat people without a delayed response as failures or as retained learners.

Report all assigned eligible cases by assigned group even if they did not complete intervention; separately describe actual intervention exposure. Do not silently switch to treatment-completer denominators. Deduplicate participant and scenario contributions according to the reviewed analysis unit. Explain if one person has multiple measures, if a class has shared instruction, or if outcome tasks are clustered. Any privacy-protective small-cell suppression must be reviewed before collection and must not hide safety concerns; no student-level data belong in this repository.

## Fictional missing-follow-up example

**Working hypothesis — arithmetic illustration only, not a study or a target.** Suppose 10 people are assigned to each hypothetical arm; each has one eligible paired pre-teaching and transfer opportunity. Both arms start at 4/10 observed correct. Later, comparator has 6/8 observed correct and targeted arm 7/7 observed correct; two comparator and three targeted outcomes are missing. Nothing below treats a missing response as wrong.

| Measure | Comparator | Targeted intervention |
| --- | ---: | ---: |
| Assigned eligible | 10 | 10 |
| Pre-teaching correct / observed | 4 / 10 | 4 / 10 |
| Transfer observed and scorable / assigned | 8/10 = 80% | 7/10 = 70% |
| Correct / observed | 6/8 = 75% | 7/7 = 100% |
| Observed correct / assigned | 6/10 = 60% | 7/10 = 70% |
| Missing transfer; status | 2 not observed; outcomes unknown | 3 not observed; outcomes unknown |

The observed-only comparison is **+25 percentage points** (100% − 75%) but excludes five people. The difference in observed-correct yield is **+10 points** (70% − 60%). Neither is an estimate of what the five missing participants would have done.

For a binary score, bound full-cohort correctness between `observed correct / assigned` and `(observed correct + missing) / assigned`. That gives 70–100% for the targeted arm and 60–80% for the comparator. The difference could range from **−10 to +40 percentage points** (70% − 80% to 100% − 60%). These are sensitivity bounds, not imputed scores or confidence intervals. Even the direction is unresolved. The totals also cannot establish paired change, delayed retention or a causal effect.

## Provisional review criteria and unresolved approvals

**Working hypothesis — discussion targets only, unapproved and untested:** Require the synthetic rehearsal to reconcile every stage and denominator, verify every item version, preserve the frozen baseline and explicitly abstain on all mandatory cases. For a separately authorized future comparison, consider these illustrative criteria, not evidence-based cutoffs:

- **Review for benefit:** For one binary transfer task per participant, consider a targeted-minus-comparator difference of at least 10 percentage points in correctness among observed responses, with at least 80% scorable follow-up in each arm. Require the lower bounds of both the prespecified uncertainty interval and the missing-data sensitivity range to exceed zero. Test delayed retention separately; do not infer it from transfer.
- **Stop or withhold judgment:** Pause for [safety concerns](DIAGNOSTIC_SAFETY_AND_ABSTENTION_V1.md#pause-and-escalation), cue leakage or compromised scoring. Below the proposed follow-up minimum, or if missingness can reverse the result, report effectiveness as unresolved and review the design. The fictional example fails both checks despite perfect observed correctness in one arm.

The proposed margin asks whether a gain would justify extra teaching time; the follow-up floor guards against reporting only easy-to-reach participants. Reviewers may reject either number. Neither is a mastery cutoff or pilot clearance.

**Open question:** Named evaluation and educational owners and qualified Physics reviewers must choose the learning construct and primary outcome, suitable comparator and allocation, sample/cluster rationale, valid window(s), permitted follow-up, missingness sensitivity, uncertainty method, meaningful effect bound, subgroup limits and pause criteria. Record dated acceptance, change or rejection with evidence and objections before any outcome review. Obtain applicable ethics, institutional, privacy/legal, safeguarding and permissions review before any real student activity. P0-6 and P0-7 remain open, the delayed interval is unresolved, and P0-9 is separate. The live pilot remains **`PAUSE`**.
