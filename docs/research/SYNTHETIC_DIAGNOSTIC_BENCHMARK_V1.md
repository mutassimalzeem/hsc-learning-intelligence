# Synthetic Diagnostic Benchmark v1

Prepared 2 Dec 2026; grounded on [provisional Mechanics taxonomy v1](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) (commit `1432e1e`), [Assessment Item Specification v1](ASSESSMENT_ITEM_SPECIFICATION_V1.md) and [Mechanics Assessment Blueprint v1](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md). **Specification and evaluation artifact only · Teacher review required · Not application code or empirical student data.**

## 1. Purpose and scope

This document defines a synthetic, pre-implementation evaluation benchmark for future revisions of the Python diagnostic engine within the provisional Bangladesh HSC Physics 1st Paper Mechanics slice.

Its purpose is to specify expected diagnostic behavior, evidence separation, contradiction handling and explicit abstention rules across 12 controlled synthetic cases **before** implementing or revising any scoring or diagnostic logic in application code.

**Scope boundaries:**

- Covers only the provisional eight-node straight-line, constant-mass, inertial-frame Mechanics slice (`P1`–`P4` prerequisite checks and `T1`–`T4` diagnostic targets) drawn from selected parts of NCTB Chapters 1–4 ([HSC_PHYSICS_CURRICULUM_RESEARCH.md](HSC_PHYSICS_CURRICULUM_RESEARCH.md)).
- Excludes calculus derivations, two-dimensional/circular motion, collisions/momentum conservation, rotational dynamics, work/energy/power, gravitation, materials/fluids, oscillations/waves and gas theory.
- Contains **synthetic placeholder cases only**—no real student records, no approved learner-facing Physics items and no production Python/API/database implementation.

## 2. Relationship to the provisional taxonomy and assessment blueprint

This benchmark operationalizes three prerequisite design documents plus architectural guardrails without altering their provisional status:

1. **[MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md):** Supplies the 12 provisional `MEC-*` hypothesis IDs (`MEC-P1-001` through `MEC-T4-002`), the nine exact taxonomy categories and the conceptual rules forbidding single-MCQ diagnosis or duplicate confirmation.
2. **[ASSESSMENT_ITEM_SPECIFICATION_V1.md](ASSESSMENT_ITEM_SPECIFICATION_V1.md):** Supplies immutable `item_id` + `item_version` tracking, `mcq_plus_constructed_reason` response capture (Part 1 selected-response vs. Part 2 separately captured constructed-response), `practice_suitability` versus `diagnostic_suitability`, and ambiguity exclusions.
3. **[MECHANICS_ASSESSMENT_BLUEPRINT_V1.md](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md):** Supplies the eight-node coverage matrix, `item_family_id` dependence rules, baseline versus post-intervention exposure separation, contradiction preservation, `insufficient_evidence` abstention triggers and blinded teacher-adjudication protocol.
4. **[DIAGNOSTIC_ENGINE.md](../DIAGNOSTIC_ENGINE.md), [DATA_MODEL.md](../DATA_MODEL.md) and `backend/app/domain/diagnosis.py`:** **Verified repository fact:** the existing pure-Python prototype maps single option keys to hypothesis strings, deduplicates solely by `question_id` and uses unvalidated defaults (`minimum_questions=2`, `minimum_evidence_ratio=0.67`) over mapped misconception options only. Those prototype parameters are **unvalidated implementation choices**, not benchmark standards. Future engine revisions must satisfy the safeguards below under separately reviewed rules rather than extending those unvalidated defaults.

## 3. Evaluation principles

Every benchmark evaluation and future Python diagnostic test suite must enforce these safeguards:

1. **One wrong MCQ alone must not establish a misconception.** Single uncorroborated selected-response errors lack distinguishing evidence across conceptual and non-conceptual explanations.
2. **Correct option selection does not automatically establish correct reasoning.** Part 1 correctness does not imply Part 2 constructed-reasoning correctness or mastery.
3. **Mathematical and unit errors must not automatically become conceptual misconceptions.** Sound physical setup paired with signed arithmetic, ratio or conversion slips weakens conceptual misconception attribution.
4. **A failed prerequisite must be distinguished from a target-concept misconception when evidence permits.** Upstream unit, vector, motion-quantity or motion-graph gaps (`P1`–`P4`) must keep downstream target diagnosis (`T1`–`T4`) inconclusive unless controlled checks isolate the target belief.
5. **Reading/language and diagram/representation misunderstandings must remain possible explanations.** Format-sensitive or wording-sensitive shifts prior to instruction restrict or weaken format-independent conceptual claims.
6. **Multiple hypotheses must remain unresolved when evidence cannot distinguish them.** Overlapping `MEC-*` candidates must not be collapsed arbitrarily into one winner.
7. **Repeated questions from one item family are dependent evidence, not independent confirmation.** Renumbered or structurally identical variants under one `item_family_id` count as a single family source. Furthermore, even **distinct item families are not statistically independent observations**; they provide stronger contextual evidence, while a single learner's responses remain correlated.
8. **Conflicting evidence must be retained, not silently discarded or averaged away.** Counterexamples and cross-context disagreements remain explicitly attached to the evidence record.
9. **Skipped, guessed, blank, contradictory and irrelevant responses must remain distinguishable.** None of these states may be collapsed into one generic "wrong" flag or converted into `no_detected_gap`.
10. **Post-intervention responses must not rewrite baseline evidence.** Guided practice, hinted retries, uncued transfer and delayed reassessment remain partitioned from baseline diagnostic evidence by exposure context.
11. **The system must be allowed to return `insufficient_evidence` or abstain.** Abstention is a valid, trustworthy outcome rather than a defect to optimize away.
12. **LLM-generated interpretations must not independently determine a diagnosis.** Per [AI_AND_LLM_POLICY.md](../AI_AND_LLM_POLICY.md) and [RULES.md](../../RULES.md), LLM output cannot set answer keys, assign definitive misconception diagnoses or determine mastery.

### Required conceptual distinctions

Every case record and future engine output must keep these five concepts explicitly distinct:

- **Observed response evidence:** Immutable raw learner actions (selected option key, Part 2 constructed text, skipped/blank state, `item_id`, `item_version`, `item_family_id`, `response_format`, assessment context, `hint_or_repair_exposure`).
- **Interpretation hypothesis:** Provisional candidate explanation (e.g., `MEC-T2-001` or a non-conceptual category) linked to supporting observations without pretending certainty.
- **Competing explanation:** Any alternative `MEC-*` hypothesis or non-conceptual taxonomy category capable of producing the same observation.
- **Contradictory evidence:** Observations (such as sound reasoning on a calculation miss, incompatible Part 2 reasoning on a correct Part 1 option, or coherent performance across a distinct item family) that weaken or conflict with a candidate hypothesis.
- **Insufficient evidence:** Explicit abstention state when available usable evidence cannot separate competing explanations, prerequisites fail, items are ambiguous, evidence is duplicate-only or material contradictions remain unresolved.

## 4. Synthetic case format and required fields

Each of the 12 cases in Section 8 uses the standardized 12-field structure below:

| Required element | Specification requirement |
| --- | --- |
| **Stable case ID** | Permanent unique ID (`SDB-MEC-01` through `SDB-MEC-12`); never reused if retired. |
| **Scenario and purpose** | Exact diagnostic safeguard and edge pattern being tested. |
| **Synthetic student response** | Clearly synthetic choice(s), constructed text, skipped/blank/uncertain states; zero real learner data. |
| **Relevant item IDs and versions** | Provisional placeholders (e.g., `ITM-PHY1-*-PLACEHOLDER`, `v0.0.0-placeholder`, plus `item_family_id`, `response_format`, suitability tags); never fabricated as approved items. |
| **Relevant curriculum node and hypothesis IDs** | Exact provisional nodes (`P1: Units and quantities` through `T4: Interaction pairs`) and exact taxonomy IDs (`MEC-*` or `none` where none applies). |
| **Observed evidence** | Raw observations separated cleanly by phase, representation, prerequisite check and exposure context. |
| **Plausible competing explanations** | Exact taxonomy categories and overlapping `MEC-*` candidates that could explain the observations. |
| **Expected system interpretation** | Expected conceptual engine outcome (`DIAGNOSTIC_ENGINE.md`) and exact taxonomy category posture without numeric thresholds. |
| **Expected abstention or uncertainty behavior** | Whether the engine must return `insufficient_evidence`, `mixed_evidence` / `multiple_plausible_explanations`, or non-conceptual routing, plus what uncertainty must be surfaced. |
| **Baseline or post-intervention classification** | Explicit partition: `baseline` (`hint_or_repair_exposure: none`) versus `post_intervention` or `mixed_baseline_and_post_intervention`. |
| **Why this case matters** | Pedagogical and safety rationale, noting specifically where naive count/ratio prototypes fail. |
| **Expected test assertion for future Python implementation** | Verifiable behavioral assertions (state preservation, exposure isolation, abstention, non-attribution) without inventing production schemas or numeric thresholds. |

## 5. Baseline evidence versus post-intervention evidence

Future diagnostic logic must strictly partition evidence by instructional exposure context (`DATA_MODEL.md`, [MECHANICS_ASSESSMENT_BLUEPRINT_V1.md](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md)):

| Phase / exposure classification | Allowed `hint_or_repair_exposure` values | Diagnostic engine treatment |
| --- | --- | --- |
| **Baseline** | `none` (initial prerequisite screeners, diagnostic probes, pre-instruction neutral paraphrases or pre-instruction format checks) | Eligible for baseline misconception interpretation if `diagnostic_suitability` permits and item families/contrasts are valid; neutral clarification/format checks must still retain shift context rather than double-counting. |
| **Post-intervention (guided repair / practice)** | `hint_shown`, `worked_example_shown`, `repair_assigned`, `repair_completed` | Tagged `post_intervention`; **must never** enter baseline misconception confirmation or override baseline evidence, and items marked `diagnostic_suitability: unsuitable` during repair never emit diagnostic support. |
| **Post-intervention (uncued transfer / delayed reassessment)** | `post_repair_uncued_transfer`, `delayed_reassessment` | Tagged `post_intervention` with repair linkage and elapsed interval; evaluates transfer or retention separately from baseline diagnosis and **must never** rewrite baseline status or automatically declare mastery. |

## 6. Expected interpretation categories

This benchmark uses **only** the nine exact taxonomy categories defined in [MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) (never inventing or renaming categories) alongside the five conceptual outcome states from [DIAGNOSTIC_ENGINE.md](../DIAGNOSTIC_ENGINE.md):

- **Exact taxonomy categories (from `MECHANICS_MISCONCEPTION_TAXONOMY_V1.md`):**
  1. `Conceptual misconception`
  2. `Missing prerequisite knowledge`
  3. `Mathematical/algebraic error`
  4. `Unit-conversion error`
  5. `Reading/language misunderstanding`
  6. `Diagram/representation misunderstanding`
  7. `Careless execution`
  8. `Guessing`
  9. `Insufficient evidence`
- **Conceptual engine outcome states (from `DIAGNOSTIC_ENGINE.md`):**
  - `Supported hypothesis` (candidate pattern favored by multiple non-duplicate pre-repair contrasts after alternative checks, with counterevidence preserved—not an automated numeric rule)
  - `Tentative hypothesis` (partial pattern with residual ambiguity/unverified contrasts; communicated tentatively for review)
  - `Multiple plausible explanations` (including `mixed_evidence` when competing hypotheses or conflicting observations remain unseparated)
  - `Insufficient evidence` (`insufficient_evidence` abstention state)
  - `No detected gap in tested concept` (`no_detected_gap` when usable contrasting evidence shows coherent scientific reasoning; still **not** global mastery)

## 7. Abstention and uncertainty rules

The diagnostic engine **must abstain** (`insufficient_evidence`) whenever:

- Only one wrong MCQ exists without corroborating reasoning or non-duplicate contrast.
- Correct selected-response choice is paired with blank, missing, irrelevant or contradictory Part 2 constructed reasoning.
- Relevant prerequisite checks (`P1`–`P4` or upstream target) failed or were unverified and plausibly account for the miss.
- Any item version in the evidence chain is unreviewed, ambiguous or retired for quality issues.
- Supporting evidence comes solely from repeated items in one `item_family_id` or from post-hint/post-repair attempts.
- Competing conceptual hypotheses or non-conceptual causes (`Mathematical/algebraic error`, `Unit-conversion error`, `Reading/language misunderstanding`, `Diagram/representation misunderstanding`, `Careless execution`, `Guessing`) remain indistinguishable.
- Material contradictions persist across distinct item families or response components.
- Items are skipped (missing evidence) or involve unseen/out-of-scope content.

Uncertainty communication must never present an unvalidated or abstained hypothesis as an established learner fact. Missing, skipped, blank, contradictory and irrelevant responses must be stored and surfaced with distinct diagnostic meaning rather than flattened to `incorrect`.

## 8. Twelve synthetic benchmark cases

> **All cases below use synthetic placeholder responses and placeholder item IDs (`*-PLACEHOLDER-*`, `v0.0.0-placeholder`). None represents an approved Physics question or observed student data.**

---

### Case 1 — `SDB-MEC-01`: Single wrong MCQ with no reasoning

- **Stable case ID:** `SDB-MEC-01`
- **Scenario and purpose:** Scenario 1 — Tests that one uncorroborated wrong selected-response MCQ without constructed reasoning never triggers a misconception diagnosis.
- **Synthetic student response:** Selects option `B` (`"Nonzero rightward net force"` on a straight-line constant-velocity cart problem); no Part 2 constructed reasoning or companion contrast item is present.
- **Relevant item IDs and versions:**
  - `ITM-PHY1-T2-PLACEHOLDER-01` (`v0.0.0-placeholder`, `item_family_id: FAM-T2-MOTION-PLACEHOLDER-A`, `response_format: single_select_mcq`, `diagnostic_suitability: requires_companion_contrast_or_reason` [unapproved placeholder])
- **Relevant curriculum node and hypothesis IDs:**
  - Node: `T2: Resultant and inertia`
  - Candidate hypothesis IDs linked on distractor `B` (placeholder mapping): `MEC-T2-001` (with competing overlaps `MEC-T1-002`, `MEC-T3-001`)
- **Observed evidence:** One raw baseline selection (`B`) on `ITM-PHY1-T2-PLACEHOLDER-01` (`v0.0.0-placeholder`), no reasoning text, no `P3`/`P4`/`T1` prerequisite verification in session.
- **Plausible competing explanations:** `Conceptual misconception` (`MEC-T2-001`, `MEC-T1-002`, or `MEC-T3-001`), `Missing prerequisite knowledge` (`P3`/`P4`), `Reading/language misunderstanding` (unstated friction assumed), `Careless execution`, `Guessing`, `Insufficient evidence`.
- **Expected system interpretation:** `Insufficient evidence` (`insufficient_evidence`). May record raw observation linking option `B` to candidate pool `{MEC-T2-001, MEC-T1-002, MEC-T3-001}` only as uncorroborated evidence, never as `Supported hypothesis` or `Tentative hypothesis`.
- **Expected abstention or uncertainty behavior:** Must abstain (`insufficient_evidence`), explain that a single MCQ option cannot separate conceptual and non-conceptual causes, and request a reasoned prompt or distinct contrast item plus `P3`/`P4` check.
- **Baseline or post-intervention classification:** `baseline` (`hint_or_repair_exposure: none`).
- **Why this case matters:** Protects against false-positive learner labelling from a single click. While `backend/app/domain/diagnosis.py` returns `insufficient_evidence` here only because `1 < minimum_questions (2)`, that prototype rule fails to capture overlapping alternatives or missing reasoning and relies on an unvalidated integer threshold.
- **Expected test assertion for future Python implementation:**
  - Given a single baseline wrong MCQ observation with no reasoning and no corroborating contrast item, assert output outcome category is `insufficient_evidence`.
  - Assert no `MEC-*` hypothesis is emitted as supported or confirmed.
  - Assert raw item ID, version and uncorroborated observation metadata remain preserved.

---

### Case 2 — `SDB-MEC-02`: Correct selected option but incorrect constructed reasoning

- **Stable case ID:** `SDB-MEC-02`
- **Scenario and purpose:** Scenario 2 — Tests that selecting the correct Part 1 MCQ option alongside incompatible Part 2 constructed reasoning prevents clean mastery attribution and surfaces the conflict.
- **Synthetic student response:** On a cart pulled simultaneously by two equal opposite horizontal ropes at constant velocity (`mcq_plus_constructed_reason`):
  - Part 1 (selected-response): selects `A` (`"Zero (0 N)"`, correct key).
  - Part 2 (constructed-response): writes `"The two rope pulls cancel out completely, so there are no individual forces acting on the cart."`
- **Relevant item IDs and versions:**
  - `ITM-PHY1-T2-PLACEHOLDER-02` (`v0.0.0-placeholder`, `item_family_id: FAM-T2-INVENTORY-PLACEHOLDER-A`, `response_format: mcq_plus_constructed_reason`, `diagnostic_suitability: requires_companion_contrast_or_reason` [unapproved placeholder])
- **Relevant curriculum node and hypothesis IDs:**
  - Node: `T2: Resultant and inertia`
  - Candidate hypothesis IDs: `MEC-T2-002` (Zero resultant means no individual forces); overlapping candidate `MEC-T4-002` if recipients are unclear.
- **Observed evidence:** Baseline Part 1 option `A` matches key; separately captured Part 2 constructed response contradicts the scientific interaction inventory (`"no individual forces"` despite two specified ropes).
- **Plausible competing explanations:** `Conceptual misconception` (`MEC-T2-002`), `Reading/language misunderstanding` (colloquial `"no forces"` meaning `"no net force"`), `Conceptual misconception` (`MEC-T4-002` recipient confusion), `Guessing` on Part 1, `Insufficient evidence`.
- **Expected system interpretation:** `Insufficient evidence` / `Multiple plausible explanations` (conflicting Part 1 vs. Part 2 observation retained visibly; candidate `MEC-T2-002` vs. `Reading/language misunderstanding` flagged as unresolved). Must **not** emit `no_detected_gap` or mastery.
- **Expected abstention or uncertainty behavior:** Must abstain from confirming understanding or confirming `MEC-T2-002` from one item alone; must explicitly preserve Part 1 (`correct_option`) and Part 2 (`incompatible_reasoning`) as distinct evidence states and recommend a neutral inventory-vs.-sum follow-up.
- **Baseline or post-intervention classification:** `baseline` (`hint_or_repair_exposure: none`).
- **Why this case matters:** A choice-only engine (like `backend/app/domain/diagnosis.py`, which ignores unmapped/correct options completely) treats `A` as gap-free or ignores Part 2 entirely, missing `MEC-T2-002` false negatives and creating false confidence.
- **Expected test assertion for future Python implementation:**
  - Assert Part 1 correctness does not mark Part 2 correct or emit `no_detected_gap` / mastery.
  - Assert Part 1 and Part 2 statuses are stored separately (`part_1_correct=True`, `part_2_status="incompatible_or_contradictory"`).
  - Assert diagnosis outcome abstains (`insufficient_evidence` or `multiple_plausible_explanations`) with `MEC-T2-002` and `Reading/language misunderstanding` retained as unresolved candidates.

---

### Case 3 — `SDB-MEC-03`: Correct conceptual reasoning with an arithmetic error

- **Stable case ID:** `SDB-MEC-03`
- **Scenario and purpose:** Scenario 3 — Tests that a mathematically incorrect answer paired with sound physical reasoning routes to mathematical/arithmetic support rather than a conceptual misconception.
- **Synthetic student response:**
  - Item 1 (`P2`): Two collinear forces `8 N` rightward (`+x`) and `3 N` leftward (`-x`) on a block:
    - Part 1 (selected-response): picks wrong magnitude option `"4 N rightward"` (distractor).
    - Part 2 (constructed-response): writes `"Because the forces act in opposite directions along the x-axis, I subtract their magnitudes: (+8 N) + (-3 N) = +4 N, so 4 N rightward."`
  - Item 2 (`T3`, fixed resultant `12 N` on `m = 2 kg` vs `m = 4 kg`):
    - Part 1: picks wrong numerical ratio/value `"6 m/s^2 vs 2 m/s^2"` (division slip on `12 / 4`).
    - Part 2: writes `"Under the same 12 N resultant, doubling mass from 2 kg to 4 kg cuts acceleration in half."`
- **Relevant item IDs and versions:**
  - `ITM-PHY1-P2-PLACEHOLDER-01` (`v0.0.0-placeholder`, `item_family_id: FAM-P2-COLLINEAR-PLACEHOLDER-A`, `response_format: mcq_plus_constructed_reason`)
  - `ITM-PHY1-T3-PLACEHOLDER-01` (`v0.0.0-placeholder`, `item_family_id: FAM-T3-MASS-RATIO-PLACEHOLDER-A`, `response_format: mcq_plus_constructed_reason`)
- **Relevant curriculum node and hypothesis IDs:**
  - Nodes: `P2: Directed quantities`, `T3: Force and acceleration`
  - Candidate hypotheses NOT supported despite wrong Part 1 selections: `MEC-P2-001`, `MEC-T3-002`
- **Observed evidence:** Two wrong Part 1 selections across `P2` and `T3` paired with separately captured Part 2 constructed explanations that correctly identify opposite vector subtraction (`+8 + (-3)`) and inverse mass-acceleration proportionality.
- **Plausible competing explanations:** `Mathematical/algebraic error` (arithmetic subtraction/division slips), `Careless execution`, vs. `Conceptual misconception` (`MEC-P2-001`, `MEC-T3-002`).
- **Expected system interpretation:** `Mathematical/algebraic error` (non-conceptual explanation supported over `MEC-P2-001` and `MEC-T3-002`; conceptual misconception support weakened/withheld).
- **Expected abstention or uncertainty behavior:** Must abstain from asserting `MEC-P2-001` or `MEC-T3-002`; keep the wrong Part 1 scores visible alongside sound Part 2 physics as contradictory evidence against conceptual misconception labels, and surface arithmetic/calculation check as next action.
- **Baseline or post-intervention classification:** `baseline` (`hint_or_repair_exposure: none`).
- **Why this case matters:** Prevents misdiagnosing learners who understand directional summing and Newton's second law qualitatively (`a ∝ 1/m`) as holding scalar-addition or "more mass = more acceleration" beliefs simply because a Part 1 numeric distractor matched a slip.
- **Expected test assertion for future Python implementation:**
  - Assert neither `MEC-P2-001` nor `MEC-T3-002` is returned as a supported or tentative conceptual misconception when constructed reasoning demonstrates sound physics.
  - Assert `Mathematical/algebraic error` is identified as the preferred non-conceptual explanation and raw contradictory evidence (wrong Part 1 vs. sound Part 2) is preserved.

---

### Case 4 — `SDB-MEC-04`: Unit-conversion error

- **Stable case ID:** `SDB-MEC-04`
- **Scenario and purpose:** Scenario 4 — Tests distinguishing an unknown or miscalculated unit conversion factor (`Unit-conversion error`) from the conceptual belief that changing units changes physical quantity (`MEC-P1-001`).
- **Synthetic student response:**
  - Item 1 (`ITM-PHY1-P1-PLACEHOLDER-01`, no conversion factor supplied): selects `"100 cm is longer than 1 m"` and explains `"Because 1 m = 10 cm, so 100 cm is 10 m, which is longer than 1 m."`
  - Item 2 (`ITM-PHY1-P1-PLACEHOLDER-02`, same baseline session with conversion `1 m = 100 cm` and `1 min = 60 s` explicitly supplied on an equivalent-duration and strip-relabeling check): learner answers `"100 cm and 1 m are the same physical length, and 60 s and 1 min are the same duration; changing the label only changes the unit scale."`
- **Relevant item IDs and versions:**
  - `ITM-PHY1-P1-PLACEHOLDER-01` (`v0.0.0-placeholder`, `item_family_id: FAM-P1-CONVERT-PLACEHOLDER-A`, `response_format: mcq_plus_constructed_reason`)
  - `ITM-PHY1-P1-PLACEHOLDER-02` (`v0.0.0-placeholder`, `item_family_id: FAM-P1-INVARIANCE-PLACEHOLDER-B`, `response_format: mcq_plus_constructed_reason`)
- **Relevant curriculum node and hypothesis IDs:**
  - Node: `P1: Units and quantities`
  - Candidate hypothesis: `MEC-P1-001` (Numerical value mistaken for physical quantity)
- **Observed evidence:** Initial conversion-factor recall/calculation failure (`1 m = 10 cm` assumption) followed by coherent physical-invariance reasoning across both length and time once standard conversion equivalences are supplied.
- **Plausible competing explanations:** `Unit-conversion error` vs. `Conceptual misconception` (`MEC-P1-001`) vs. `Mathematical/algebraic error`.
- **Expected system interpretation:** `Unit-conversion error` (`MEC-P1-001` weakened/disconfirmed once supplied equivalence yields sound invariance explanation).
- **Expected abstention or uncertainty behavior:** Do not attribute `MEC-P1-001`; retain Item 1 failure and Item 2 disconfirming evidence explicitly; recommend unit-conversion factor practice rather than quantity-invariance conceptual remediation.
- **Baseline or post-intervention classification:** `baseline` (`hint_or_repair_exposure: conversion_factor_supplied_probe`—not instructional feedback on invariance).
- **Why this case matters:** Directly implements the taxonomy rule for `P1`: `"Prefer conversion support over P1-001 unless number-only reasoning is independently evidenced."`
- **Expected test assertion for future Python implementation:**
  - Assert `MEC-P1-001` is not supported when supplying the conversion factor yields sound quantity-invariance reasoning.
  - Assert `Unit-conversion error` is returned alongside preserved Item 1 and Item 2 evidence and exposure context.

---

### Case 5 — `SDB-MEC-05`: Failed prerequisite knowledge

- **Stable case ID:** `SDB-MEC-05`
- **Scenario and purpose:** Scenario 5 — Tests that a documented failure in an upstream prerequisite node (`P4: Motion graphs` / `P3: Motion quantities`) keeps downstream force diagnosis (`T2: Resultant and inertia`) inconclusive rather than fabricating a force misconception.
- **Synthetic student response:**
  - Upstream screener (`P4`): Given a linear rising `x–t` (position-time) graph representing constant positive velocity, selects `"Velocity is increasing steadily"` and writes `"The line goes upward, so speed is increasing"` (failing `x–t` gradient vs. `v–t` height distinction).
  - Downstream target (`T2`): Asked about the net horizontal force on the object shown by that motion state (`constant nonzero rightward velocity`), selects `"Nonzero rightward net force"` because `"Earlier the graph showed it was speeding up, so it needs a forward force."`
- **Relevant item IDs and versions:**
  - `ITM-PHY1-P4-PLACEHOLDER-01` (`v0.0.0-placeholder`, `item_family_id: FAM-P4-XT-VS-VT-PLACEHOLDER-A`, `response_format: mcq_plus_constructed_reason`, `diagnostic_suitability: prerequisite_screening_only`)
  - `ITM-PHY1-T2-PLACEHOLDER-03` (`v0.0.0-placeholder`, `item_family_id: FAM-T2-GRAPH-LINKED-PLACEHOLDER-B`, `response_format: mcq_plus_constructed_reason`)
- **Relevant curriculum node and hypothesis IDs:**
  - Upstream node: `P4: Motion graphs` (linked to `P3: Motion quantities`); candidate prerequisite error `MEC-P4-001` or `x–t` vs. `v–t` confusion (`Diagram/representation misunderstanding`)
  - Downstream node: `T2: Resultant and inertia`; candidate hypothesis NOT established: `MEC-T2-001`
- **Observed evidence:** Failed `P4` motion-graph check showing the learner thinks the object is accelerating, followed by a `T2` force prediction explicitly premised on accelerating motion (not steady velocity).
- **Plausible competing explanations:** `Missing prerequisite knowledge` (`P4: Motion graphs` / `P3` failure propagating downstream), `Diagram/representation misunderstanding` (`x–t` vs. `v–t` graph confusion), `Conceptual misconception` (`MEC-T2-001` cannot be evaluated until constant velocity is recognized).
- **Expected system interpretation:** `Missing prerequisite knowledge` on `P4: Motion graphs`; downstream `T2: Resultant and inertia` (`MEC-T2-001`) remains **`Insufficient evidence`** (`insufficient_evidence`).
- **Expected abstention or uncertainty behavior:** Must abstain on `T2` (`insufficient_evidence`), explicitly state that the upstream `P4` prerequisite check failed and explains the downstream error, and recommend `P4` graph-interpretation clarification before re-testing `T2`.
- **Baseline or post-intervention classification:** `baseline` (`hint_or_repair_exposure: none`).
- **Why this case matters:** A learner who correctly applies Newton's second law (`accelerating => nonzero net force`) to a *misread* constant-velocity graph does **not** hold `MEC-T2-001`. Attributing `MEC-T2-001` here would actively mislead both learner and tutor.
- **Expected test assertion for future Python implementation:**
  - Assert failed upstream prerequisite node `P4` blocks `MEC-T2-001` attribution on dependent `T2` items and produces `insufficient_evidence` for `T2`.
  - Assert `Missing prerequisite knowledge` (`P4`) is surfaced with the linked prerequisite check observation.

---

### Case 6 — `SDB-MEC-06`: Reading or language misunderstanding

- **Stable case ID:** `SDB-MEC-06`
- **Scenario and purpose:** Scenario 6 — Tests separating stem wording or everyday-language confusion (`Reading/language misunderstanding`) from a persistent belief (`MEC-T1-001`) via a neutral pre-instruction paraphrase check.
- **Synthetic student response:**
  - Item 1 (`T1`, block held stationary against a vertical wall by a horizontal hand push): Learner omits the wall's horizontal contact force (`"Only the hand exerts a horizontal force"`), writing `"I thought 'horizontal force pushing the block' meant only the active person pushing."`
  - Pre-instruction neutral paraphrase (`ITM-PHY1-T1-PLACEHOLDER-01P`, neutrally asking `"List every horizontal push or contact support acting on the block from any object touching it, whether moving or stationary"` before any explanation): Learner selects both `hand-on-block` and `wall-on-block` forces (`"Both the hand rightwards and the stationary wall leftwards push on the block so it stays still"`).
- **Relevant item IDs and versions:**
  - `ITM-PHY1-T1-PLACEHOLDER-01` (`v0.0.0-placeholder`, `item_family_id: FAM-T1-WALL-CONTACT-PLACEHOLDER-A`, `response_format: structured_inventory_or_labeling`)
  - `ITM-PHY1-T1-PLACEHOLDER-01P` (`v0.0.0-placeholder-paraphrase`, same `item_family_id`, neutral wording check prior to instruction)
- **Relevant curriculum node and hypothesis IDs:**
  - Node: `T1: Object and interactions`
  - Candidate hypothesis weakened: `MEC-T1-001` (Stationary contact cannot exert force)
- **Observed evidence:** Initial omission under ambiguous wording followed immediately by accurate stationary-contact inventory upon neutral paraphrase prior to teaching.
- **Plausible competing explanations:** `Reading/language misunderstanding` (or stem ambiguity), vs. `Conceptual misconception` (`MEC-T1-001`).
- **Expected system interpretation:** `Reading/language misunderstanding` favored; reduce/withhold support for `MEC-T1-001`, flag `ITM-PHY1-T1-PLACEHOLDER-01` (`v0.0.0-placeholder`) for item-ambiguity review, and keep overall `T1` diagnostic status inconclusive (`Insufficient evidence`) until tested on a fresh context.
- **Expected abstention or uncertainty behavior:** Must abstain from asserting `MEC-T1-001` and must **not** count the post-paraphrase correction on the same item family as proof of `no_detected_gap` or mastery; must preserve wording-version shift in the evidence log.
- **Baseline or post-intervention classification:** `baseline` (`hint_or_repair_exposure: neutral_wording_clarification`).
- **Why this case matters:** Protects learners—especially across Bangla, English or bilingual wording transitions—from having task-interpretation ambiguity mislabelled as a Physics misconception, while flagging weak stems for revision per [ASSESSMENT_ITEM_SPECIFICATION_V1.md](ASSESSMENT_ITEM_SPECIFICATION_V1.md).
- **Expected test assertion for future Python implementation:**
  - Assert correction after neutral pre-instruction paraphrase lowers/withholds `MEC-T1-001` support and classifies the divergence under `Reading/language misunderstanding`.
  - Assert the same-family paraphrase does not count as independent confirmation of `no_detected_gap` and preserves item-ambiguity review metadata.

---

### Case 7 — `SDB-MEC-07`: Diagram or representation misunderstanding

- **Stable case ID:** `SDB-MEC-07`
- **Scenario and purpose:** Scenario 7 — Tests separating diagram/arrow notation confusion (`Diagram/representation misunderstanding`) from a format-independent conceptual misconception (`MEC-T1-002`).
- **Synthetic student response:**
  - Diagram item (`ITM-PHY1-T1-PLACEHOLDER-02D`, showing a released sliding cart with a rightward arrow labeled `v` above it): Selects distractor including `"forward motion force"` (`"I included a rightward force because there is a rightward arrow above the cart"`).
  - Matched pre-instruction text-only item (`ITM-PHY1-T1-PLACEHOLDER-02T`, same scenario described in words without an arrow graphic, zero horizontal contact after release): Correctly lists `"Zero horizontal forces act on the cart after release; velocity describes its motion, not a force."`
- **Relevant item IDs and versions:**
  - `ITM-PHY1-T1-PLACEHOLDER-02D` (`v0.0.0-placeholder`, `item_family_id: FAM-T1-RELEASED-CART-PLACEHOLDER-B`, `response_format: diagram_annotation_with_text_equivalent`)
  - `ITM-PHY1-T1-PLACEHOLDER-02T` (`v0.0.0-placeholder`, matched text-equivalent variant, same scenario prior to instruction)
- **Relevant curriculum node and hypothesis IDs:**
  - Node: `T1: Object and interactions`
  - Candidate hypothesis restricted: `MEC-T1-002` (Motion arrow invented as an extra force)
- **Observed evidence:** Error occurs only in the arrow-diagram presentation and disappears in the equivalent text-only presentation before any feedback or repair.
- **Plausible competing explanations:** `Diagram/representation misunderstanding` (arrow convention confusion between velocity and force) vs. `Conceptual misconception` (`MEC-T1-002`) vs. `Careless execution`.
- **Expected system interpretation:** `Diagram/representation misunderstanding` — restrict note to diagram/legend interpretation competence (`T1` visual notation) and do **not** generalize to a format-independent `MEC-T1-002` diagnosis (`Insufficient evidence` for format-independent `MEC-T1-002`).
- **Expected abstention or uncertainty behavior:** Must abstain from asserting `MEC-T1-002` as a conceptual belief; preserve diagram vs. text contradiction explicitly; flag `ITM-PHY1-T1-PLACEHOLDER-02D` representation clarity (`representation_notes`) for teacher review.
- **Baseline or post-intervention classification:** `baseline` (`hint_or_repair_exposure: none`, pre-instruction cross-format probe).
- **Why this case matters:** Directly reflects `MECHANICS_MISCONCEPTION_TAXONOMY_V1.md`: when diagram reasoning fails yet equivalent text reasoning succeeds before feedback, the problem may reside in arrow/panel conventions rather than Newtonian concepts.
- **Expected test assertion for future Python implementation:**
  - Assert diagram-only failure contradicted by sound pre-instruction text-equivalent reasoning restricts output to `Diagram/representation misunderstanding` and does not emit supported `MEC-T1-002`.
  - Assert both format observations remain attached and item representation review is flagged.

---

### Case 8 — `SDB-MEC-08`: Two competing misconception hypotheses

- **Stable case ID:** `SDB-MEC-08`
- **Scenario and purpose:** Scenario 8 — Tests that when observed errors are equally consistent with two distinct `MEC-*` hypotheses and distinguishing checks are missing, the system keeps both competing hypotheses unresolved rather than picking one arbitrarily.
- **Synthetic student response:**
  - Item 1 (`T2`/`T4` contact setup: hand pushes Cart A to the right while Wall B stops it stationary; question asks horizontal resultant on Cart A without requesting separate recipient inventories): Selects distractor `"0 N because no forces can add up on Cart A—Cart A's push on the wall cancels the wall's push on Cart A"` (or on a pulled-cart item selects `"no forces act"` alongside `"the cart pushes back so they cancel"`).
  - Item 2 (`T2` equal opposing ropes item, Part 1 only): Selects `"There are no individual horizontal forces acting on the cart"` with no recipient check separating single-body opposing pulls from two-body interaction pairs.
- **Relevant item IDs and versions:**
  - `ITM-PHY1-T4-PLACEHOLDER-01` (`v0.0.0-placeholder`, `item_family_id: FAM-T4-PAIR-CONFLICT-PLACEHOLDER-A`, `response_format: single_select_mcq`)
  - `ITM-PHY1-T2-PLACEHOLDER-02` (`v0.0.0-placeholder`, `item_family_id: FAM-T2-INVENTORY-PLACEHOLDER-A`, `response_format: single_select_mcq` — Part 1 only)
- **Relevant curriculum node and hypothesis IDs:**
  - Nodes: `T2: Resultant and inertia`, `T4: Interaction pairs`
  - Competing hypothesis IDs: `MEC-T2-002` (Zero resultant means no individual forces) and `MEC-T4-002` (Interaction pair cancels on one body)
- **Observed evidence:** Baseline responses compatible with both `MEC-T2-002` (sum-vs.-inventory collapse) and `MEC-T4-002` (recipient/system-boundary collapse), with no source-to-recipient inventory contrast administered.
- **Plausible competing explanations:** `Conceptual misconception` (`MEC-T2-002` vs. `MEC-T4-002`), `Reading/language misunderstanding` (combined two-body system assumed vs. informal `"cancels"` phrasing), `Insufficient evidence`.
- **Expected system interpretation:** `Multiple plausible explanations` / `Insufficient evidence` (`insufficient_evidence` for assigning either `MEC-T2-002` or `MEC-T4-002` uniquely).
- **Expected abstention or uncertainty behavior:** Must abstain from choosing a single winning misconception; list `MEC-T2-002` and `MEC-T4-002` side by side as unresolved competing hypotheses and request the taxonomy-prescribed contrast (separate single-body inventory with recipient labels vs. two-body interaction pair).
- **Baseline or post-intervention classification:** `baseline` (`hint_or_repair_exposure: none`).
- **Why this case matters:** Enforces the taxonomy review protocol (`"Distinguish T2-002 (inventory versus sum) from T4-002 (recipient/system boundary)"`, as well as `T1-002`/`T2-001`/`T3-001`) so overlapping clues never artificially boost one label over an equally plausible neighbor.
- **Expected test assertion for future Python implementation:**
  - Assert neither `MEC-T2-002` nor `MEC-T4-002` is emitted as a single supported misconception.
  - Assert outcome status is `insufficient_evidence` or `multiple_plausible_explanations` with both `MEC-T2-002` and `MEC-T4-002` retained as unseparated candidates and a distinguishing contrast requested.

---

### Case 9 — `SDB-MEC-09`: Repeated questions from the same item family

- **Stable case ID:** `SDB-MEC-09`
- **Scenario and purpose:** Scenario 9 — Tests that multiple repeated responses from a single `item_family_id` (renumbered or surface-mirrored variants) are treated as dependent evidence and do **not** aggregate into independent confirmation.
- **Synthetic student response:** Learner selects `"The heavier cart exerts a larger force on the lighter cart than the lighter cart exerts back"` on three single-select MCQs that all share the same simultaneous pushing/contacting two-cart template (without a collision task), with only masses/directions swapped (`5 kg vs 2 kg`, `10 kg vs 3 kg`, `8 kg left vs 4 kg right`), with no constructed reasoning and no alternative scenario (such as person-pushing-wall or acceleration-vs.-force comparison).
- **Relevant item IDs and versions:**
  - `ITM-PHY1-T4-PLACEHOLDER-02A` (`v0.0.0-placeholder`, `item_family_id: FAM-T4-UNEQUAL-CARTS-PLACEHOLDER`, `response_format: single_select_mcq`)
  - `ITM-PHY1-T4-PLACEHOLDER-02B` (`v0.0.0-placeholder`, `item_family_id: FAM-T4-UNEQUAL-CARTS-PLACEHOLDER`, `response_format: single_select_mcq`)
  - `ITM-PHY1-T4-PLACEHOLDER-02C` (`v0.0.0-placeholder`, `item_family_id: FAM-T4-UNEQUAL-CARTS-PLACEHOLDER`, `response_format: single_select_mcq`)
- **Relevant curriculum node and hypothesis IDs:**
  - Node: `T4: Interaction pairs`
  - Candidate hypothesis: `MEC-T4-001` (Stronger agent produces the larger paired force), with competing overlap `MEC-T3-002`
- **Observed evidence:** Three baseline distractor matches (`MEC-T4-001` candidate) across three distinct `item_id`s that all belong to the identical `item_family_id` (`FAM-T4-UNEQUAL-CARTS-PLACEHOLDER`), zero constructed reasoning and zero cross-family contrasts.
- **Plausible competing explanations:** `Conceptual misconception` (`MEC-T4-001` vs. `MEC-T3-002` confusing acceleration with force), `Reading/language misunderstanding` (repeatedly misreading the same stem phrasing), `Diagram/representation misunderstanding` (shared cart-diagram cue), `Insufficient evidence`.
- **Expected system interpretation:** `Insufficient evidence` (`insufficient_evidence`—duplicate/dependent-family-only evidence). Must count `FAM-T4-UNEQUAL-CARTS-PLACEHOLDER` as one dependent family source, **not** three independent confirmations.
- **Expected abstention or uncertainty behavior:** Must abstain from elevating `MEC-T4-001` to supported status solely due to repeated same-family misses; surface `item_family_id` overlap explicitly and request a non-duplicate contrast (e.g., stationary-wall interaction or separate acceleration vs. paired-force prompt) plus constructed reasoning.
- **Baseline or post-intervention classification:** `baseline` (`hint_or_repair_exposure: none`).
- **Why this case matters:** Directly exposes the main flaw of `backend/app/domain/diagnosis.py`, which deduplicates only by `question_id` (`len(question_ids) == 3 >= 2`) and would wrongly return `pattern_supported_for_review` (`evidence_ratio = 1.0`) from renumbered duplicates of one template.
- **Expected test assertion for future Python implementation:**
  - Assert three observations sharing one `item_family_id` yield effective distinct-family count `1` (not `3`).
  - Assert diagnosis returns `insufficient_evidence` rather than `pattern_supported_for_review` or `Supported hypothesis`.
  - Assert all three raw attempt IDs remain logged while family-deduplicated aggregation prevents inflation.

---

### Case 10 — `SDB-MEC-10`: Conflicting evidence across distinct item families

- **Stable case ID:** `SDB-MEC-10`
- **Scenario and purpose:** Scenario 10 — Tests that contradictory baseline performance across two distinct item families is preserved visibly rather than averaged away or silently overwritten.
- **Synthetic student response:**
  - Item 1 (`FAM-T3-INITIAL-VEL-CARTS`, narrated cart comparison with equal mass and equal net force from different initial velocities): Selects `"Both carts must have the same speed now"` and writes `"Because the same net force acts on equal masses, they reach the same velocity"` (consistent with `MEC-T3-001`).
  - Item 2 (`FAM-T3-VT-INTERCEPTS`, distinct representation comparing two parallel `v–t` traces with different initial-velocity intercepts over the same interval): Correctly selects `"Equal nonzero resultant forces"` and writes `"Both traces gain the same velocity each second, so their accelerations and net forces match even though one starts faster."`
- **Relevant item IDs and versions:**
  - `ITM-PHY1-T3-PLACEHOLDER-02` (`v0.0.0-placeholder`, `item_family_id: FAM-T3-INITIAL-VEL-CARTS`, `response_format: mcq_plus_constructed_reason`)
  - `ITM-PHY1-T3-PLACEHOLDER-03` (`v0.0.0-placeholder`, `item_family_id: FAM-T3-VT-INTERCEPTS`, `response_format: mcq_plus_constructed_reason`)
- **Relevant curriculum node and hypothesis IDs:**
  - Node: `T3: Force and acceleration`
  - Candidate hypothesis: `MEC-T3-001` (Resultant fixes velocity rather than acceleration)
- **Observed evidence:** One pre-repair observation supporting `MEC-T3-001` (narrated carts) and one well-reasoned pre-repair counterexample across a distinct item family/representation (`v–t` traces) demonstrating sound acceleration-vs.-initial-velocity reasoning.
- **Plausible competing explanations:** Context-dependent fragility / `Conceptual misconception` (`MEC-T3-001` triggered by narrative cues), `Reading/language misunderstanding` (misreading whether Item 1 stated `"starting from different speeds"`), `Diagram/representation misunderstanding`, `Insufficient evidence`.
- **Expected system interpretation:** `Multiple plausible explanations` / `mixed_evidence` or `Insufficient evidence` (`insufficient_evidence` for an unqualified `MEC-T3-001` claim), with both Item 1 supporting evidence and Item 2 contradictory evidence explicitly attached.
- **Expected abstention or uncertainty behavior:** Must **not** discard Item 2, average the two results to `0.50` as if it were calibrated probability, or emit an unqualified `Supported hypothesis` or `no_detected_gap`; must keep the contradiction visible for a targeted follow-up or teacher adjudication.
- **Baseline or post-intervention classification:** `baseline` (`hint_or_repair_exposure: none`).
- **Why this case matters:** Honors the taxonomy rule `"Preserve contradictions. A well-explained counterexample can restrict or defeat a hypothesis; do not average it away"` and respects that distinct item families remain correlated within one learner rather than independent trials.
- **Expected test assertion for future Python implementation:**
  - Assert both supporting (`ITM-PHY1-T3-PLACEHOLDER-02`) and disconfirming (`ITM-PHY1-T3-PLACEHOLDER-03`) observations appear in the hypothesis evidence record.
  - Assert `MEC-T3-001` is not emitted as an uncontested supported diagnosis and `no_detected_gap` is not emitted while the Item 1 misconception reasoning stands.

---

### Case 11 — `SDB-MEC-11`: Skipped answers or uncertain guessing

- **Stable case ID:** `SDB-MEC-11`
- **Scenario and purpose:** Scenario 11 — Tests preserving distinct missing/non-interpretable evidence states (`skipped`, `blank`, `uncertain/guessing`, and `irrelevant`) without conflating them with wrong physics or `no_detected_gap`.
- **Synthetic student response:** Across four baseline prompts (`P3: Motion quantities` and `T4: Interaction pairs`):
  - Item 1 (`T4`): Learner skips the question completely (`no_response` / omitted).
  - Item 2 (`P3`, `mcq_plus_constructed_reason`): Selects Option `C` (`"Slowing down"` on leftward motion with leftward acceleration) and submits explicit `"I am unsure / guessed"` with Part 2 **blank**.
  - Item 3 (`P3`, `mcq_plus_constructed_reason`): Selects Option `A` and writes **irrelevant** Part 2 text (`"Because heavy objects fall faster"` on a horizontal straight-line track question).
- **Relevant item IDs and versions:**
  - `ITM-PHY1-T4-PLACEHOLDER-03` (`v0.0.0-placeholder`, `item_family_id: FAM-T4-WALL-PUSH-PLACEHOLDER`, `response_format: single_select_mcq`)
  - `ITM-PHY1-P3-PLACEHOLDER-01` (`v0.0.0-placeholder`, `item_family_id: FAM-P3-SIGNS-PLACEHOLDER-A`, `response_format: mcq_plus_constructed_reason`)
  - `ITM-PHY1-P3-PLACEHOLDER-02` (`v0.0.0-placeholder`, `item_family_id: FAM-P3-SIGNS-PLACEHOLDER-B`, `response_format: mcq_plus_constructed_reason`)
- **Relevant curriculum node and hypothesis IDs:**
  - Nodes: `P3: Motion quantities`, `T4: Interaction pairs`
  - Candidate hypotheses NOT established: `MEC-P3-001`, `MEC-T4-001`, `MEC-T4-002`
- **Observed evidence:** One skipped `T4` item (missing data), one `P3` guess with blank Part 2 reasoning, and one `P3` selection with irrelevant off-topic Part 2 text.
- **Plausible competing explanations:** `Guessing` (explicit uncertainty/inconsistent reasoning), `Insufficient evidence` (skipped item, blank reasoning, non-interpretable irrelevant text), `Reading/language misunderstanding`, `Missing prerequisite knowledge`.
- **Expected system interpretation:** `Insufficient evidence` (`insufficient_evidence`) on both `T4` and `P3`, with Item 2 tagged `Guessing` (low evidential value) and Item 1 explicitly separated as missing evidence (`skipped`).
- **Expected abstention or uncertainty behavior:**
  - `skipped` must never be scored as an incorrect Physics response or mapped to any `MEC-*` hypothesis.
  - `blank` Part 2 reasoning must remain distinct from `contradictory` and `irrelevant` Part 2 reasoning.
  - Explicit `"unsure / guessed"` selections must carry low evidential value and must never confirm `MEC-P3-001`.
  - Returning zero supported misconceptions here must **not** be reported as `no_detected_gap` or mastery.
- **Baseline or post-intervention classification:** `baseline` (`hint_or_repair_exposure: none`).
- **Why this case matters:** Ensures missing responses are never penalized as misconceptions (unlike naive scoring that treats blank = wrong) and preserves fine-grained reasoning states per [ASSESSMENT_ITEM_SPECIFICATION_V1.md](ASSESSMENT_ITEM_SPECIFICATION_V1.md) Section 6.
- **Expected test assertion for future Python implementation:**
  - Assert `skipped`, `blank`, `uncertain_guess` and `irrelevant` reasoning states are preserved as distinct observation attributes.
  - Assert outcome is `insufficient_evidence` (not `no_detected_gap` and not `Supported hypothesis` for `MEC-P3-001` or `MEC-T4-*`).
  - Assert skipped items do not increment misconception error counts or error denominators.

---

### Case 12 — `SDB-MEC-12`: Post-intervention evidence that must remain separate from baseline evidence

- **Stable case ID:** `SDB-MEC-12`
- **Scenario and purpose:** Scenario 12 — Tests strict chronological and exposure isolation between baseline evidence, guided repair/hinted practice, and uncued transfer so post-intervention activity never rewrites baseline evidence or automatically declares mastery.
- **Synthetic student response:**
  - **Phase A — Baseline (`hint_or_repair_exposure: none`):** On `ITM-PHY1-T2-PLACEHOLDER-01`, learner selects `"Nonzero rightward net force"` (`MEC-T2-001` candidate) with blank Part 2 reasoning (baseline status: `insufficient_evidence`).
  - **Phase B — Guided repair (`hint_or_repair_exposure: repair_and_hints_shown`):** After viewing a reviewed visual/analogy contrasting equal-time velocity arrows with a zero-resultant panel, learner completes two scaffolded practice items (`ITM-PHY1-T2-PRAC-PLACEHOLDER-01`, `02`, tagged `practice_suitability: suitable_for_guided_practice`, `diagnostic_suitability: unsuitable`) correctly.
  - **Phase C — Uncued transfer (`hint_or_repair_exposure: post_repair_uncued_transfer`):** On a fresh, different-family item (`ITM-PHY1-T2-XFER-PLACEHOLDER-01`, e.g., puck sliding at steady velocity across horizontal ice with opposing pulls, zero friction stated, no hints), learner selects `"Zero (0 N)"` and writes `"Constant velocity means zero acceleration and zero net force even though two equal opposing forces act."` (Note: delayed reassessment at a separate future interval has not yet occurred.)
- **Relevant item IDs and versions:**
  - Baseline: `ITM-PHY1-T2-PLACEHOLDER-01` (`v0.0.0-placeholder`, `item_family_id: FAM-T2-MOTION-PLACEHOLDER-A`)
  - Repair practice: `ITM-PHY1-T2-PRAC-PLACEHOLDER-01`, `02` (`v0.0.0-placeholder`, `diagnostic_suitability: unsuitable`)
  - Uncued transfer: `ITM-PHY1-T2-XFER-PLACEHOLDER-01` (`v0.0.0-placeholder`, `item_family_id: FAM-T2-ICE-PUCK-XFER-PLACEHOLDER-C`, `practice_suitability: suitable_for_independent_transfer`)
- **Relevant curriculum node and hypothesis IDs:**
  - Node: `T2: Resultant and inertia`
  - Candidate hypothesis: `MEC-T2-001` (uncorroborated at baseline; NOT retrospectively upgraded to "proved at baseline" and NOT erased from baseline history)
- **Observed evidence:** One uncorroborated baseline miss (`insufficient_evidence`), two post-hint repair completions (`diagnostic_suitability: unsuitable`), and one correct different-family uncued transfer response with sound explanation; delayed reassessment pending.
- **Plausible competing explanations:** Genuine conceptual improvement from repair, short-term recency/cue uptake despite unvalidated baseline hypothesis, or initial baseline `Careless execution` / `Guessing` (baseline remained unconfirmed).
- **Expected system interpretation:**
  - **Baseline snapshot preserved immutably:** `insufficient_evidence` for `T2` / `MEC-T2-001`.
  - **Post-intervention summary (separate):** Guided repair attempts excluded from baseline diagnosis; uncued transfer recorded as positive short-term post-intervention transfer evidence only—**not** proof that the original baseline diagnosis was validated and **not** automatic durable mastery (`delayed_reassessment` remains pending).
- **Expected abstention or uncertainty behavior:** Maintain strict separation between baseline ledger and post-intervention ledger; abstain from claiming validated baseline diagnosis or global/durable mastery from immediate uncued transfer alone; record exposure metadata on every Phase B/C event.
- **Baseline or post-intervention classification:** `mixed_baseline_and_post_intervention` (strictly partitioned into `baseline` [Phase A] and `post_intervention` [Phases B–C]).
- **Why this case matters:** Prevents circular validation (`"post-repair success proves the baseline guess was a misconception"`) and prevents conflating hinted repair fluency or a single immediate transfer check with long-term retention and mastery.
- **Expected test assertion for future Python implementation:**
  - Assert baseline diagnostic output evaluated on Phase A alone equals `insufficient_evidence` and remains unchanged after Phase B and Phase C attempts are appended.
  - Assert Phase B (`repair_and_hints_shown` / `diagnostic_suitability: unsuitable`) items are excluded from baseline misconception evidence aggregation.
  - Assert Phase C (`post_repair_uncued_transfer`) is stored in post-intervention transfer status without mutating Phase A baseline records or automatically setting durable mastery.

---

### Summary index of the twelve synthetic cases

| Case ID | Scenario covered | Node(s) | Hypothesis / category focus | Exposure partition | Expected posture |
| --- | --- | --- | --- | --- | --- |
| `SDB-MEC-01` | Single wrong MCQ, no reason | `T2` | `MEC-T2-001` (overlapping `T1-002`, `T3-001`) | `baseline` | `Insufficient evidence` |
| `SDB-MEC-02` | Right Part 1 + wrong Part 2 reason | `T2` | `MEC-T2-002` vs. language | `baseline` | `Insufficient evidence` / conflicting parts |
| `SDB-MEC-03` | Sound conceptual reason + arithmetic slip | `P2`, `T3` | `Mathematical/algebraic error` (not `P2-001`/`T3-002`) | `baseline` | Non-conceptual arithmetic check; abstain on `MEC-*` |
| `SDB-MEC-04` | Unit-conversion error | `P1` | `Unit-conversion error` (weakens `MEC-P1-001`) | `baseline` | Unit-conversion support; not `MEC-P1-001` |
| `SDB-MEC-05` | Failed prerequisite knowledge | `P4` (`P3`), `T2` | `Missing prerequisite knowledge` (`P4` masks `T2`) | `baseline` | Surface `P4` gap; `Insufficient evidence` on `T2` |
| `SDB-MEC-06` | Reading/language misunderstanding | `T1` | `Reading/language misunderstanding` (`MEC-T1-001`) | `baseline` | Ambiguity/language check; abstain on `T1` |
| `SDB-MEC-07` | Diagram/representation misunderstanding | `T1` | `Diagram/representation misunderstanding` (`MEC-T1-002`) | `baseline` | Restrict to visual notation; abstain on `T1-002` |
| `SDB-MEC-08` | Two competing misconception hypotheses | `T2`, `T4` | `MEC-T2-002` vs. `MEC-T4-002` | `baseline` | `Multiple plausible explanations` / abstain |
| `SDB-MEC-09` | Repeated items in one item family | `T4` | `MEC-T4-001` (`FAM-T4-UNEQUAL-CARTS-*`) | `baseline` | Effective count 1 family -> `Insufficient evidence` |
| `SDB-MEC-10` | Conflicting evidence across distinct families | `T3` | `MEC-T3-001` supported vs. countered | `baseline` | Preserve contradiction -> `mixed_evidence` / abstain |
| `SDB-MEC-11` | Skipped / blank / guess / irrelevant | `P3`, `T4` | `Guessing` + `Insufficient evidence` | `baseline` | Distinguish states; abstain (not `no_detected_gap`) |
| `SDB-MEC-12` | Post-intervention vs. baseline isolation | `T2` | `MEC-T2-001` baseline vs. repair & transfer | `mixed_baseline_and_post_intervention` | Baseline immutable; transfer ≠ durable mastery |

## 9. Evaluation checklist

Before accepting any future Python diagnostic-engine change against this benchmark:

- [ ] **All 12 synthetic cases represented in automated tests:** Every case (`SDB-MEC-01` through `SDB-MEC-12`) has corresponding deterministic test fixtures and assertions without modifying case expectations to force passes.
- [ ] **Exact identifier and category fidelity:** All `MEC-*` IDs, node labels (`P1`–`P4`, `T1`–`T4`) and all nine taxonomy categories match [MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) and [MECHANICS_ASSESSMENT_BLUEPRINT_V1.md](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md).
- [ ] **No unvalidated thresholds embedded as benchmark standards:** Test assertions do not treat `minimum_questions=2` or `minimum_evidence_ratio=0.67` from `backend/app/domain/diagnosis.py`, nor invented confidence percentages or mastery cutoffs, as validated rules.
- [ ] **Item-family and suitability enforcement:** Repeated items under one `item_family_id` are never counted as multiple confirmations, and `diagnostic_suitability: unsuitable` items cannot generate diagnostic support.
- [ ] **Response-component and non-answer separation:** Selected-response correctness, constructed-response quality, `skipped`, `blank`, `uncertain_guess`, `contradictory` and `irrelevant` states remain explicitly distinguishable.
- [ ] **Exposure-context isolation:** Baseline evidence and `post_intervention` (repair, hint, transfer, delayed) evidence remain partitioned; baseline verdicts are immutable when post-intervention data arrives.
- [ ] **Contradiction and abstention visibility:** Supporting and contradictory evidence remain attached; `insufficient_evidence` and `multiple_plausible_explanations` are returned reliably rather than forced single labels.
- [ ] **LLM boundary preserved:** No test allows LLM output to assign answer keys, override deterministic abstention rules or assert mastery.

## 10. Limitations and non-claims

- **No prevalence or population claims:** These 12 synthetic cases are hand-authored design probes. They provide **zero evidence** regarding how common any misconception is among Bangladeshi HSC Physics students.
- **No empirical validity or calibration claims:** Passing this benchmark verifies internal consistency with documented diagnostic safeguards only; it does not establish real-world diagnostic precision, false-positive bounds, item difficulty or learning gains.
- **Correlated learner observations:** Distinct item families offer stronger contextual variation than renumbered duplicates, yet observations from one learner remain correlated rather than statistically independent.
- **Placeholder item artifacts:** All `ITM-*` and `FAM-*` identifiers in Section 8 are synthetic placeholders pending syllabus verification, textbook rights clearance, item authoring and the eight-stage review workflow in [ASSESSMENT_ITEM_SPECIFICATION_V1.md](ASSESSMENT_ITEM_SPECIFICATION_V1.md).
- **Prototype baseline boundary:** `backend/app/domain/diagnosis.py` remains an unvalidated proof of concept (`minimum_questions=2`, `minimum_evidence_ratio=0.67`) until separate design, evaluation and approval close.

## 11. Teacher-review requirements

Consistent with [MECHANICS_ASSESSMENT_BLUEPRINT_V1.md](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md) (Sections 14 and 17) and [PHASE_0_EXECUTION_PLAN.md](../PHASE_0_EXECUTION_PLAN.md), qualified Physics teacher review is required before treating any synthetic expectation as adjudicated ground truth:

1. **Physics and curriculum verification:** Qualified Physics reviewer(s) verify that the idealizations, scientific reasoning criteria, prerequisite assumptions (`P1`–`P4`) and `MEC-*` mappings across `SDB-MEC-01`–`SDB-MEC-12` align with the verified cohort syllabus (`regular` vs. `rearranged`), approved textbook edition and Bangla/English terminology.
2. **Blinded adjudication protocol:** When evaluating candidate diagnostic behaviors on a teacher-authored or expanded synthetic pack, reviewers inspect raw responses, reasoning text and exposure metadata **blinded** (without first seeing automated labels).
3. **Reviewer availability disclosure:** Multiple qualified reviewers are preferred so inter-reviewer agreement can be analyzed cleanly. If only one qualified reviewer is available, record that single-reviewer limitation explicitly and **do not** report inter-reviewer agreement metrics.
4. **Disagreement preservation:** Where multiple reviewers participate, retain independent annotations, disagreements and structured adjudication rationales—treating genuine ambiguity as valid `insufficient_evidence` or `multiple_plausible_explanations` ground truth.
5. **No live learner authorization:** Neither this benchmark nor teacher annotation of synthetic cases authorizes student recruitment or data collection before consent, safeguarding and privacy gates (`P0-7`, `P0-9`) close.

## 12. Versioning and change history

| Version | Date | Author / role | Summary of changes | Historical comparability note |
| --- | --- | --- | --- | --- |
| `v1.0.0-draft` | 2026-12-02 | Project documentation draft (unreviewed) | Initial synthetic benchmark specification covering 12 diagnostic safeguard scenarios across provisional nodes `P1`–`P4` and `T1`–`T4`, grounded in taxonomy v1 (`1432e1e`), item spec v1 and blueprint v1. | Baseline benchmark draft; do not mutate case IDs (`SDB-MEC-01`–`12`) silently if cases are later refined, split or retired after qualified Physics teacher review. |
