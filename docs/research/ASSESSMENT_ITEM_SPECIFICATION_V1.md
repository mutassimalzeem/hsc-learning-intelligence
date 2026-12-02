# Assessment Item Specification v1

Prepared 2 Dec 2026; grounded on [curriculum research](HSC_PHYSICS_CURRICULUM_RESEARCH.md) (commit `f3b6563`) and [provisional Mechanics taxonomy v1](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) (commit `1432e1e`). **Proposed specification · Teacher review required · Not an approved item bank or production schema.**

## 1. Purpose and scope

This specification defines a reusable, versioned documentation contract for authoring, reviewing, classifying and maintaining assessment items across the platform, starting with the provisional Bangladesh HSC Physics 1st Paper Mechanics slice.

Its primary goals are to:

- Ensure every item separates scientific content, curriculum provenance, pedagogical purpose, diagnostic evidence boundaries and review governance.
- Distinguish clearly between whether an item is suitable for **practice** (`practice_suitability`), **diagnostic inference** (`diagnostic_suitability`), or both.
- Support the product loop (`Diagnose → Explain → Repair → Verify → Reassess`) documented in [CURRICULUM_AND_CONTENT.md](../CURRICULUM_AND_CONTENT.md) and [DIAGNOSTIC_ENGINE.md](../DIAGNOSTIC_ENGINE.md).
- Preserve immutable version traceability so historical learner attempts remain interpretable when items are revised, merged or retired.

This is a **documentation-only specification**. It does not define a production database schema, API payload, scoring formula, diagnostic confidence threshold or approved set of Physics questions. It does not authorize authoring a production item bank or collecting learner responses before the relevant curriculum, review and safety gates close.

## 2. Status and evidence limitations

All evidence labels follow [PHASE_0_EXECUTION_PLAN.md](../PHASE_0_EXECUTION_PLAN.md) and [HSC_PHYSICS_CURRICULUM_RESEARCH.md](HSC_PHYSICS_CURRICULUM_RESEARCH.md):

- **Official source of truth:** Official current HSC curriculum documents and qualified Physics teacher review govern scientific correctness, curriculum alignment, wording and item validity.
- **Provisional scope:** The current eight-node Mechanics slice (`P1`–`P4` prerequisite checks and `T1`–`T4` diagnostic targets) and the 12 hypotheses (`MEC-P1-001` through `MEC-T4-002`) in [MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) are **Working hypotheses / Proposed interpretations**, not official curriculum standards or empirically validated findings.
- **Unresolved applicability:** Pilot education board, exam year, regular versus irregular/improvement syllabus applicability (noted in curriculum source `S3`), teaching language (`Bangla`, `English` or bilingual), approved textbook edition, errata and content-use rights remain unresolved.
- **No validation claims:** This document claims no teacher approval, student validation, diagnostic precision, false-positive bounds, item difficulty calibration, misconception prevalence, learning gain or mastery rule.
- **No quotas:** Item authoring must follow diagnostic evidence needs and qualified reviewer capacity rather than any arbitrary 50–100-item quota.
- **Existing prototype limits:** The pure-Python prototype in `backend/app/domain/diagnosis.py` maps single options to strings and counts distinct question IDs with unvalidated defaults (`2` questions, `0.67` ratio). That prototype does not enforce item versions, suitability separation, item-family independence or competing-explanation checks.

## 3. Item identity and versioning

Every item specification record must carry unambiguous identity, version and lifecycle fields so content changes never overwrite or distort historical evidence.

| Field | Requirement and rules |
| --- | --- |
| `item_id` | Stable, human-readable, permanently unique item identifier across all versions (for example `ITM-PHY1-T2-0001` in documentation, kept distinct from `MEC-*` hypothesis IDs; never reuse a retired or rejected `item_id` for a different item). |
| `item_version` | Immutable version string for a specific authored state (for example semantic versioning `v1.0.0`, or structured draft revision `v0.1.0-draft` prior to approved release). Any change to presented text, diagram, idealizations, options, key or diagnostic mappings after pilot/learner exposure requires a new version. |
| `status` | Lifecycle state of this version: e.g. `draft`, `in_review`, `pilot_only`, `approved`, `superseded`, `merged`, `rejected` or `retired`. Only `approved` items (or explicitly consented `pilot_only` items after earlier review gates) may be presented in an assessment context. |

**Companion grouping note (non-schema):** Items that share the same physical scenario, diagram template, mathematical structure or surface wording cue (such as renumbered values or simple paraphrases) should also carry an authoring-level item-family label (detailed in [MECHANICS_ASSESSMENT_BLUEPRINT_V1.md](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md)) so repeated items from one family are not mistaken for independent diagnostic evidence.

## 4. Curriculum and concept references

Every item must trace explicitly to official curriculum sources and provisional concept nodes while keeping official anchors separate from proposed instructional decompositions.

| Field | Requirement and rules |
| --- | --- |
| `curriculum_reference` | Authoritative source identifier, document title, version/date, paper, chapter, outcome number(s) and page reference (preserving both PDF viewer and printed page numbers where applicable, e.g., NCTB Curriculum 2012 baseline `S2`), plus board/cohort syllabus notice applicability and approved textbook edition/page once verified. Mark `Unverified — pending cohort/textbook check` if applicability is unresolved. |
| `subject` | Official subject name (currently candidate `Physics` within provisional Bangladesh HSC Science focus). |
| `paper` | Official paper designation (currently candidate `1st Paper`). |
| `chapter_or_topic` | Official chapter placement and topic title (for the provisional Mechanics slice: selected boundaries within Chapters 1–4 as mapped in [HSC_PHYSICS_CURRICULUM_RESEARCH.md](HSC_PHYSICS_CURRICULUM_RESEARCH.md); never silently expand into excluded topics such as calculus derivations, projectiles, collisions, rotation, work/energy, gravitation, materials, oscillations, waves or gas theory). |
| `concept_node_ids` | One or more concept node identifiers from the active map (for the provisional slice, only `P1`, `P2`, `P3`, `P4`, `T1`, `T2`, `T3` or `T4`; clearly mark provisional until teacher approval). |

## 5. Learning objective and prerequisite references

Items must distinguish the targeted learning objective from upstream prerequisites needed to interpret a student's response safely.

| Field | Requirement and rules |
| --- | --- |
| `learning_objective_ids` | One or more targeted objective identifiers linked to `concept_node_ids`. Until an official/teacher-reviewed objective list exists, use clearly marked provisional placeholders (for example `LO-T2-01 (provisional placeholder)` matching [MECHANICS_ASSESSMENT_BLUEPRINT_V1.md](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md)) and never present them as official NCTB objective codes. |
| `prerequisite_node_ids` | Upstream node IDs assumed by the item (for instance, `T2` items normally depend on `P3`, `P4`, `T1`, and indirectly `P1`/`P2`, plus basic arithmetic/axis conventions). Recording prerequisites ensures that a downstream error is not misread as a conceptual misconception when an upstream unit, direction, motion or graph prerequisite fails. |

## 6. Question stem and response format

An item's prompt and response mechanism must prevent unstated physical assumptions from acting as hidden confounders.

| Field | Requirement and rules |
| --- | --- |
| `stem` | Complete problem statement, scenario, explicit physical idealizations and task prompt. For the provisional Mechanics slice, stems must explicitly state: (a) the selected body or system boundary, (b) the coordinate axis/sign convention where direction matters, (c) inertial reference frame and straight-line/constant-mass conditions, (d) relevant external interactions/contacts and (e) idealized zero horizontal resistance wherever assumed. |
| `response_format` | Exact interaction structure: e.g. `single_select_mcq`, `multi_select`, `two_tier_selected_response`, `mcq_plus_constructed_reason`, `short_constructed_response`, `structured_inventory_or_labeling` or `diagram_annotation_with_text_equivalent`. Record whether an accompanying constructed explanation or second selected-response tier is required. |
| `options` | *Required where applicable* (all selected-response, matching, inventory-selection, `two_tier_selected_response` or Part 1 of `mcq_plus_constructed_reason`; omit or mark `not_applicable` for pure open constructed responses or the constructed-response part of a hybrid item). Each option must have a stable option key (e.g., `A`, `B`, `C`, `D`, or tier-specific keys `1A`..`1D`, `2A`..`2D`), exact displayed text, any linked diagram/visual label and a tag indicating whether it is the correct key or a distractor. Never rely on option display order as a permanent key if shuffling is ever used. |

**Clarification for `mcq_plus_constructed_reason` (documentation contract):**

- Part 1 is a selected-response component (`options`).
- Part 2 is a separately captured constructed-response component.
- Correctness of Part 1 does not imply correctness of Part 2.
- Missing, blank, contradictory or irrelevant reasoning in Part 2 must remain distinguishable rather than collapsed into a single pass/fail flag.
- This exact response structure is a documentation contract for authoring and review, not an implemented API contract or database schema.

## 7. Correct answer and scientific rationale

| Field | Requirement and rules |
| --- | --- |
| `correct_answer` | Exact expected key(s) for selected-response formats, or explicit acceptability boundaries/rubric criteria for constructed-response, inventory or hybrid items. Must specify how partial or mixed patterns are treated (for example: Part 1 option key matches, while Part 2 constructed reasoning is missing, blank, irrelevant or scientifically incompatible). |
| `answer_rationale` | Complete, scientifically sound explanation of why `correct_answer` follows from the stated model, idealizations and laws, written for teacher verification. Must also explain why the stated physical restrictions (e.g., straight-line constant mass, idealized zero resistance) make the answer unambiguous, and note any edge cases where an arithmetic slip with sound physics or an incompatible explanation alongside a right option changes interpretation. |

## 8. Distractor specification and rationale

| Field | Requirement and rules |
| --- | --- |
| `distractor_rationales` | Structured entry for every non-correct option (or anticipated incorrect constructed-response pattern). Each entry must record: (a) the option/pattern identifier, (b) the plausible student thought process or error mechanism leading to it (referencing a taxonomy hypothesis ID or non-conceptual error category such as unit error, signed arithmetic slip, wording ambiguity or diagram misread), (c) why it is scientifically invalid under the item's stated assumptions and (d) whether the distractor is **conflated** (reachable by multiple distinct error causes) or **differentiating** (aligned primarily with one candidate belief after prerequisites/wording are checked). |

Do not include implausible "filler" options merely to reach four choices if doing so obscures real reasoning patterns; equally, do not claim a distractor isolates a single belief if multiple error paths produce the same choice.

## 9. Diagnostic hypothesis mapping

| Field | Requirement and rules |
| --- | --- |
| `diagnostic_hypothesis_ids` | List of provisional misconception identifiers from [MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) (such as `MEC-T2-001` or `MEC-T4-002`) that responses to this item may inform, or `none` if the item is for practice, baseline prerequisite screening or non-diagnostic transfer only. |

**Strict mapping rule:** A `diagnostic_hypothesis_ids` entry indicates a **candidate hypothesis for evidence linkage**, never an automatic rule that choosing option X proves misconception Y. Use exact taxonomy IDs only; do not invent new IDs inside item files without updating and reviewing the taxonomy.

## 10. Competing explanations

| Field | Requirement and rules |
| --- | --- |
| `alternative_explanations` | Explicit list of plausible non-target causes that could produce the exact same wrong response—or an unexpectedly correct response. Must inspect both (a) overlapping taxonomy hypotheses (such as `MEC-T1-002`, `MEC-T2-001` and `MEC-T3-001`, or `MEC-T2-002` and `MEC-T4-002`) and (b) non-conceptual categories from the taxonomy: missing prerequisite knowledge (`P1`–`P4`), mathematical/algebraic error, unit-conversion error, reading/language misunderstanding, diagram/representation misunderstanding, unstated real-world assumption (e.g. hidden friction), careless execution and guessing. |

## 11. Required distinguishing evidence

| Field | Requirement and rules |
| --- | --- |
| `distinguishing_evidence` | Concrete evidence required *within* the item (for instance, a coupled reasoning tier or separate source-and-recipient inventory) or *across* paired follow-up/contrast tasks to separate `diagnostic_hypothesis_ids` from each entry in `alternative_explanations`. Must specify what controlled variable, representation switch, neutral paraphrase, prerequisite probe or axis reversal differentiates the competing explanations, and note that reworded duplicates in the same item family do not provide independent confirmation. |

## 12. Disconfirming evidence and ambiguity risks

| Field | Requirement and rules |
| --- | --- |
| `disconfirming_evidence` | Observable response patterns that weaken, bound or contradict the target misconception hypothesis on this item or its follow-ups—for example: (a) sound conceptual reasoning paired with a pure arithmetic or unit-conversion slip, (b) immediate coherent self-correction following a neutral wording/axis clarification before instruction, (c) correct physical predictions when surface format changes from diagram to text or (d) an incompatible explanation attached to the scientifically correct option. Also document **ambiguity risks**—specific words, visual cues, unstated constraints or colloquial terms (such as "no force" vs "zero resultant", or "deceleration" vs "negative acceleration") that could invalidate diagnostic claims if left unclear. |

A question with unresolved ambiguity risks, unreviewed scientific assumptions or indistinguishable competing explanations **must not** be used to assign a specific misconception hypothesis.

## 13. Practice suitability versus diagnostic suitability

`practice_suitability` and `diagnostic_suitability` are **distinct, mandatory fields** and must never be collapsed into a single "ready/approved" flag.

| Field | Requirement and rules |
| --- | --- |
| `practice_suitability` | Records whether and how the item may be used for learning practice, worked examples, guided repair or uncued transfer: e.g. `unsuitable`, `suitable_for_guided_practice`, `suitable_for_independent_transfer`, `suitable_for_delayed_reassessment` or `restricted_held_out` (reserved strictly for evaluation/verification so learners do not see or memorize it during practice). |
| `diagnostic_suitability` | Records whether responses to the item may enter diagnostic evidence aggregation: e.g. `unsuitable`, `prerequisite_screening_only`, `requires_companion_contrast_or_reason`, `suitable_as_contrast_probe` or `diagnostic_candidate_after_review`. Must state explicit exclusion conditions (for instance: "Never use post-repair or hinted attempts as pre-repair diagnostic support"). |

**Core separation rules:**

- **Practice without diagnosis:** A question can be clear, pedagogically valuable and `suitable_for_guided_practice` while remaining `diagnostic_suitability: unsuitable`—for example, if multiple misconceptions lead to the same distractor, if it shares heavy surface cues with worked repair examples, or if it omits a reasoning check needed to separate arithmetic slips from conceptual beliefs.
- **Ambiguity blocks diagnosis:** Any item with ambiguous wording, unreviewed physics idealizations or indistinguishable alternative explanations must have `diagnostic_suitability: unsuitable` until revised and re-verified.
- **Held-out protection:** Items designated for uncued transfer verification, delayed reassessment or blinded diagnostic evaluation should be marked `restricted_held_out` (or `suitable_for_independent_transfer` / `suitable_for_delayed_reassessment`) so practice sessions do not leak their exact surface cues.

## 14. Difficulty and cognitive demand

| Field | Requirement and rules |
| --- | --- |
| `difficulty` | Author/reviewer **provisional** qualitative estimate (e.g. `foundational`, `core` or `challenging`), explicitly labeled uncalibrated until empirical pilot evaluation. Never record guessed pass-rates or fabricate IRT parameters. |
| `cognitive_demand` | Primary reasoning demand expected of the learner under the stated model: e.g. `convention_and_unit_check`, `qualitative_concept_discrimination`, `controlled_variable_comparison`, `representation_translation`, `interaction_inventory_and_justification` or `multi_step_synthesis_within_slice`. |

## 15. Accessibility, language and representation notes

Aligned with [DESIGN.md](../DESIGN.md) and [HSC_PHYSICS_CURRICULUM_RESEARCH.md](HSC_PHYSICS_CURRICULUM_RESEARCH.md):

| Field | Requirement and rules |
| --- | --- |
| `accessibility_notes` | Screen-reader text equivalents (`alt` descriptions and structured data summaries) for every diagram, graph or arrow panel; non-color visual cues (labels, arrowheads, line styles and text tags rather than color alone to distinguish velocity from force or positive from negative); keyboard-operable selection/inventory interactions; clear math/unit formatting and mobile-width readability without horizontal scrolling or visual crowding. |
| `language_notes` | Teaching/assessment language status (`Bangla`, `English` or `Bilingual`—currently unresolved for the pilot), readability level, avoidance of unnecessarily dense prose or double negatives, verification against legacy Bangla font-encoding artifacts (do not copy garbled PDF extraction text) and terminology alignment with the approved textbook edition once verified. Note any terms with everyday vs Physics meanings (e.g., "steady", "rest", "push", "reaction"). |
| `representation_notes` | Explicit graphic and notational conventions: separate panels or distinct arrow/legend styling when both velocity and force appear; explicit positive coordinate axis arrow; labeled graph axes, scales and zero intercepts; consistent SI units and symbols; and format-parity notes indicating whether a non-diagram text equivalent exists to separate representation errors from conceptual beliefs. |

## 16. Authoring and review metadata

| Field | Requirement and rules |
| --- | --- |
| `author` | Author name or contributor handle, authoring role, creation date and whether any LLM drafting assistance was used (per [AI_AND_LLM_POLICY.md](../AI_AND_LLM_POLICY.md), LLMs may draft candidate variants for review only and can never validate answer keys, curriculum claims or diagnostic validity). |
| `reviewer` | Qualified Physics subject-teacher reviewer identifier (recorded only with appropriate permission per [PHASE_0_EXECUTION_PLAN.md](../PHASE_0_EXECUTION_PLAN.md)), qualification summary/role, or `pending_qualified_review`. |
| `review_status` | Current workflow stage matching Section 17 (`Draft`, `Subject review`, `Ambiguity check`, `Answer-key verification`, `Diagnostic suitability review`, `Pilot`, `Revision`, `Approved release`, plus terminal/archive dispositions `Rejected`, `Merged` or `Retired`). |
| `review_history` | Append-only chronological record of every review step: date, reviewer role/ID, workflow stage checked, disposition (`pass`, `revision_requested`, `narrowed`, `rejected`, `unresolved`), specific scientific/wording/ambiguity findings and adjudication notes. |
| `revision_history` | Append-only version log linking each `item_version` to date, editor, summary of changes, version-bump classification (editorial vs semantic) and whether prior diagnostic mappings changed. |
| `content_rights_or_source_notes` | Provenance and intellectual-property clearance: e.g. `Original author creation for project review`, or exact textbook/board/open-licensed source citation with license/permission confirmation. Never copy proprietary coaching sheets, unverified textbooks or copyrighted exam papers without documented rights. |

## 17. Review workflow and release gates

Per [CURRICULUM_AND_CONTENT.md](../CURRICULUM_AND_CONTENT.md), every item must progress sequentially through this exact review workflow:

**Draft → subject review → ambiguity check → answer-key verification → diagnostic suitability review → pilot → revision → approved release**

```
Draft
  └─► Subject review (syllabus anchor, Physics model accuracy, stated idealizations)
        └─► Ambiguity check (wording, Bangla/English parity, unstated assumptions, diagram clarity)
              └─► Answer-key verification (independent solve, rubric boundaries, distractor validity)
                    └─► Diagnostic suitability review (competing causes, distinguishing/disconfirming checks, practice vs diagnostic flags)
                          └─► Pilot (consented, bounded observation under agreed evaluation protocol)
                                └─► Revision (address pilot anomalies, ambiguity or weak distractors; bump item_version)
                                      └─► Approved release (all gates signed off; eligible only for designated role)
```

### Mandatory diagnostic and semantic rules across workflow gates

1. **Practice suitability does not imply diagnostic suitability:** A question can be suitable for practice (`practice_suitability` approved) while remaining unsuitable for diagnosing a unique misconception (`diagnostic_suitability: unsuitable`) when distractors overlap, reasoning is unprobed or item-family cues leak solutions.
2. **Correct option with incompatible reasoning stays inconclusive:** Selecting `correct_answer` alongside contradictory, irrelevant or misconception-consistent Part 2 reasoning (or leaving reasoning blank/missing where required) must be recorded as inconclusive (`insufficient_evidence` or conflicting observation), never treated as clean mastery or unambiguous error.
3. **Wrong numerical answer with sound physics does not automatically support a misconception:** If a learner sets up the correct interaction inventory, directions and physical law but makes an arithmetic or unit-conversion mistake, weaken or withhold conceptual misconception support and route to prerequisite/calculation review.
4. **Ambiguity or indistinguishable alternatives forbid specific diagnosis:** Any item with ambiguous wording, unreviewed scientific assumptions, missing idealization statements or indistinguishable competing explanations must never be used to assign a specific misconception label.
5. **Traceability of rejected, merged or retired versions:** Items or item versions that are `rejected`, `merged` into another item or `retired` must remain permanently readable in the version archive with their reason, replacement/merge target (if any) and date—never deleted or overwritten.
6. **Exact historical version reference:** Every historical student or pilot attempt must continue to reference the exact `item_id` and `item_version` presented at the time of attempt (`DATA_MODEL.md`), regardless of later edits, merges or retirements.

### Release gates before any live learner presentation

An item cannot reach `Approved release` until all of the following gates are explicitly satisfied and logged in `review_history`:

- Target board, exam cohort/year, syllabus applicability and language are confirmed for the pilot (`P0-2`).
- `content_rights_or_source_notes` confirms lawful authoring or explicit license/permission.
- Qualified Physics teacher sign-off confirms scientific correctness, syllabus boundary compliance, key accuracy and distractor plausibility.
- Accessibility and representation checks pass (non-color cues, text equivalents, mobile readability, clear axis/arrow legends).
- Diagnostic suitability (if claimed) is supported by explicit distinguishing/disconfirming evidence rules and non-duplicate item-family tagging, and checked against teacher-adjudicated evaluation rules before automated inference (`P0-6` / `P0-8`).

## 18. Revision history and historical-attempt compatibility

Content evolution must never silently rewrite past evidence:

- **Immutability once exposed:** As soon as an `item_version` has been used in a blinded teacher adjudication, pilot session or learner attempt, that version becomes immutable.
- **Version classification:**
  - *Pre-exposure draft edits* update draft version tags without affecting historical attempts.
  - *Editorial/accessibility adjustments* that do not alter physical conditions, mathematical quantities, option wording meaning or diagrams require a documented minor version increment and still preserve exact text snapshots if already seen by learners.
  - *Semantic changes* (altering stem assumptions, numbers, axis conventions, diagrams, option meanings, `correct_answer`, `distractor_rationales`, `diagnostic_hypothesis_ids` or suitability classifications) require a **major version increment** (e.g. `v1.0.0` → `v2.0.0`), fresh progression through the relevant review gates and a clear note in `revision_history` explaining backward-compatibility breaks.
- **Merges, splits and retirements:** When two items merge or an item splits, record `merged_from` / `superseded_by` references inside `revision_history` while keeping both historical `item_id` + `item_version` records intact.
- **No silent re-scoring:** Later updates to an item key or hypothesis mapping must never retroactively mutate previously recorded raw responses or historical diagnoses without an explicitly versioned re-evaluation audit record.

## 19. Item acceptance checklist

Use this checklist during authoring and qualified review before moving an item past review gates:

- [ ] **Identity and version:** `item_id`, immutable `item_version`, `status` and item-family grouping are populated and unique.
- [ ] **Curriculum and scope:** `curriculum_reference`, `subject`, `paper`, `chapter_or_topic` and `concept_node_ids` trace to verified anchors and stay strictly inside approved slice exclusions (no silent calculus, projectiles, friction/inclines, collisions, energy or rotation).
- [ ] **Objectives and prerequisites:** `learning_objective_ids` (clearly marked provisional if unapproved) and `prerequisite_node_ids` are recorded.
- [ ] **Unambiguous stem and idealizations:** `stem` states selected body/system, inertial frame, straight-line/constant-mass conditions, axis convention, contacts and zero-resistance idealization where used.
- [ ] **Key and distractors:** `correct_answer`, `answer_rationale` and every entry in `distractor_rationales` are scientifically verified, with clear rubric boundaries for constructed/two-tier responses.
- [ ] **Diagnostic discipline:** `diagnostic_hypothesis_ids` uses exact taxonomy IDs (or `none`), `alternative_explanations` covers overlapping hypotheses and non-conceptual errors, and both `distinguishing_evidence` and `disconfirming_evidence` (plus ambiguity risks) are explicit.
- [ ] **Separated suitability:** `practice_suitability` and `diagnostic_suitability` are evaluated independently; ambiguous or conflated items are blocked from diagnostic use.
- [ ] **Provisional labels respected:** `difficulty` and `cognitive_demand` do not fabricate empirical statistics; no numerical diagnostic threshold is embedded.
- [ ] **Accessibility, language and representations:** `accessibility_notes`, `language_notes` and `representation_notes` address alt-text, non-color cues, Bangla/English parity and clear velocity-vs-force arrow separation.
- [ ] **Governance and provenance:** `author`, `reviewer`, `review_status`, `review_history`, `revision_history` and `content_rights_or_source_notes` are complete without unverified sources or fabricated review claims.

## 20. Illustrative, non-approved item-specification template

> **CONCEPTUAL ILLUSTRATIVE TEMPLATE ONLY — NOT TEACHER-APPROVED, NOT A VALIDATED QUESTION, NOT FOR STUDENT OR DIAGNOSTIC USE.**
>
> This single placeholder illustrates how all required fields fit together for one provisional `T2` specification aligned with the synthetic example in [MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md). It uses `mcq_plus_constructed_reason`, in which Part 1 is a selected-response component and Part 2 is a separately captured constructed-response component; correctness of Part 1 does not imply correctness of Part 2, and missing, blank, contradictory or irrelevant Part 2 reasoning must remain distinguishable. This structure is a documentation contract only, not an implemented API or database schema. Wording, options, rationale and diagnostic mappings have **not** undergone qualified Physics teacher review, ambiguity testing, curriculum/textbook verification or pilot evaluation.

```yaml
item_id: "ITM-PHY1-T2-TEMPLATE-0001"
item_version: "v0.1.0-template-draft"
status: "draft"

curriculum_reference: >
  NCTB National Curriculum 2012: Physics, Classes XI-XII (S2),
  viewer p.32 (printed p.31), Chapter 4 (Newtonian mechanics),
  selected outcomes 3-4. Cohort/board syllabus applicability and
  approved textbook edition/page: UNRESOLVED (requires P0-2 verification).
subject: "Physics"
paper: "1st Paper"
chapter_or_topic: "Chapter 4: Newtonian mechanics (provisional straight-line constant-mass slice only)"
concept_node_ids:
  - "T2"
learning_objective_ids:
  - "LO-T2-01 (provisional placeholder — requires qualified teacher review)"
prerequisite_node_ids:
  - "P3"
  - "P4"
  - "T1"

stem: >
  [ILLUSTRATIVE PLACEHOLDER — NOT FOR LEARNER USE]
  A cart of constant mass m moves in a straight horizontal line toward the
  right along a flat track in an inertial reference frame. Take rightward as
  the positive direction. Horizontal air resistance and track friction are
  negligible (zero horizontal resistance). Two horizontal ropes pull on the
  cart at the same instant with equal-magnitude forces in opposite directions
  (one pull rightward, one equal pull leftward), while the cart is already
  moving rightward at constant velocity v.
  Part 1: What is the horizontal resultant (net) force on the cart at this instant?
  Part 2: Briefly explain why, naming the horizontal forces acting on the cart.
response_format: "mcq_plus_constructed_reason"
options:
  - key: "A"
    text: "Zero (0 N)"
    role: "correct_answer"
  - key: "B"
    text: "Nonzero and directed to the right (in the direction of motion)"
    role: "distractor"
  - key: "C"
    text: "Nonzero and directed to the left (opposing motion)"
    role: "distractor"
  - key: "D"
    text: "There are no individual horizontal forces acting on the cart"
    role: "distractor"

correct_answer:
  part_1_selected_response_key: "A"
  part_2_constructed_response_rubric: >
    Separately captured free-text explanation: must identify that two nonzero
    opposing horizontal pulls of equal magnitude act on the cart and sum
    vectorially to zero resultant, compatible with constant nonzero rightward
    velocity in an inertial frame. Part 1 correctness does not imply Part 2
    correctness; missing, blank, contradictory or irrelevant Part 2 responses
    must remain explicitly distinguishable.
answer_rationale: >
  Under the stated straight-line constant-mass inertial-frame model with zero
  horizontal resistance, two horizontal forces of equal magnitude and opposite
  direction act on the cart. Along the rightward-positive axis, (+F) + (-F) = 0 N.
  By Newton's first/second law, zero resultant corresponds to zero acceleration,
  so an object already moving rightward at constant velocity maintains that
  constant velocity without requiring a net forward force.

distractor_rationales:
  - key: "B"
    plausible_reasoning: >
      Believes steady rightward motion requires a net rightward force to keep
      going (MEC-T2-001), or adds an invented forward motion force (MEC-T1-002),
      or conflates sustained velocity with resultant direction (MEC-T3-001).
    scientific_invalidation: >
      With only equal opposing horizontal pulls and negligible resistance, no
      unbalanced rightward force exists; constant velocity implies zero acceleration
      and zero resultant.
    differentiation_note: "Conflated across MEC-T2-001, MEC-T1-002 and MEC-T3-001 without Part 2."
  - key: "C"
    plausible_reasoning: >
      Assumes unstated backward friction/drag despite the stated idealization,
      or misinterprets rightward motion as requiring a slowing force.
    scientific_invalidation: >
      Horizontal resistance is explicitly stated as negligible and the cart moves
      at constant velocity, so no net leftward force acts.
    differentiation_note: "May indicate reading/assumption issue rather than conceptual target."
  - key: "D"
    plausible_reasoning: >
      Treats zero vector sum as meaning no individual forces act on the cart
      (MEC-T2-002), or treats the two pulls as informally cancelling out of existence.
    scientific_invalidation: >
      Two distinct rope interactions still act on the cart; cancelling in a sum
      leaves resultant = 0 N while keeping both forces in the interaction inventory.
    differentiation_note: "Candidate signal for MEC-T2-002; still requires wording check."

diagnostic_hypothesis_ids:
  - "MEC-T2-001"
  - "MEC-T2-002"
alternative_explanations:
  - "Overlapping conceptual hypotheses: MEC-T1-002 (invented motion force) or MEC-T3-001 (force fixes velocity)."
  - "Missing prerequisite knowledge: P2 signed vector addition, P3 velocity constancy or T1 force inventory."
  - "Reading/language misunderstanding: colloquial 'no force' used to mean 'zero net force', or ignoring 'constant velocity' / 'negligible resistance'."
  - "Unstated everyday-world assumption: assuming hidden track friction balances a larger forward force."
  - "Careless execution or guessing (especially if Part 2 is blank or incoherent)."
distinguishing_evidence: >
  Item family: FAM-T2-HORIZ-PULL-PLACEHOLDER (do not double-count renumbered variants).
  Requires Part 2 explanation naming both horizontal forces and why the sum is zero,
  plus a contrasting non-duplicate item (e.g. comparing rest vs constant velocity vs
  changing velocity under stated forces, or checking P2 signed sum independently) to
  separate MEC-T2-001 from MEC-T1-002/MEC-T3-001 and MEC-T2-002 from informal wording.
disconfirming_evidence: >
  Part 1 is B or C due to an arithmetic sign slip while Part 2 explicitly states
  that equal opposing pulls yield zero net force; OR learner gives a coherent
  non-zero-force inventory after neutral clarification of 'resultant vs individual
  force'; OR learner selects A with incompatible reasoning ('no forces act at all'),
  which keeps Part 1 inconclusive rather than confirming mastery.
  Ambiguity risks: everyday interpretation of 'zero resistance' or Bangla/English
  translation equivalence of 'resultant/net force'.

practice_suitability: >
  unsuitable_until_reviewed (candidate future role after review: suitable_for_guided_practice
  with scaffolded force-inventory feedback; do not use as held-out transfer if shown in repair).
diagnostic_suitability: >
  unsuitable_until_reviewed (requires Part 2 reasoning plus a non-duplicate contrast item;
  never infer a misconception from Part 1 alone or from post-hint retries).

difficulty: "core (provisional uncalibrated estimate — not empirical student data)"
cognitive_demand: "qualitative_concept_discrimination_and_justification"

accessibility_notes: >
  Provide structured text description of any accompanying cart-and-rope diagram;
  label rightward (+x) axis explicitly in text; never rely on arrow color alone
  to separate velocity from force arrows; ensure Part 1 and Part 2 work via keyboard
  and narrow mobile screens.
language_notes: >
  Language (Bangla/English/bilingual) unresolved. Verify exact Bangla terms for
  'resultant force', 'constant velocity' and 'negligible resistance' with qualified
  Physics teacher and approved textbook edition before authoring learner copy.
representation_notes: >
  If paired with a visual, place velocity arrow in a separate motion panel above
  the force diagram with explicit legends so motion arrows are not visually
  confused with force vectors.

author: "Documentation template author (placeholder — not a domain-reviewed item)"
reviewer: "pending_qualified_review"
review_status: "Draft"
review_history:
  - date: "2026-12-02"
    stage: "Draft"
    reviewer_role: "Documentation author"
    disposition: "illustrative_template_only"
    notes: "Created solely to demonstrate field structure; not submitted for subject review."
revision_history:
  - version: "v0.1.0-template-draft"
    date: "2026-12-02"
    editor: "Documentation author"
    change_type: "initial_template"
    summary: "Initial non-approved illustrative specification template."
content_rights_or_source_notes: >
  Original synthetic placeholder adapted strictly from the synthetic illustration
  in MECHANICS_MISCONCEPTION_TAXONOMY_V1.md; no third-party textbook text copied.
```
