# Backend Shared Contracts v1

Prepared 4 Dec 2026 on `main` at `5d4d198`. **Status: Proposed · Pending Zeem review · Not an approved schema, API or diagnostic rule set.**

## 1. Status and ownership

| Item | Value |
| --- | --- |
| Contract version | `1.0.0-proposed` |
| Author / task | Tahsin — task #1 `docs/backend-contracts-v1` |
| Required agreement | Zeem (diagnostic domain models, misconception library, evidence rules, shared error handling). M0 criterion: "API contracts agreed before feature integration" — this document does not meet it until Zeem records agreement. |
| Required subject review | Qualified Physics teacher for every curriculum, item, misconception, diagnostic-outcome, mastery and intervention *semantic*. Field shapes here do not imply any semantic is approved. |
| Supersedes | Nothing. [API_CONTRACTS.md](API_CONTRACTS.md) and [DATA_MODEL.md](DATA_MODEL.md) remain the planning baseline; this document refines them and changes neither. |
| Downstream consumers | #4 curriculum domain, #5 question domain, #6 question versioning, #7 Mechanics seed data; Zeem's `feat/diagnostic-domain-models`, `feat/misconception-library`, `feat/diagnostic-evidence-rules`, `feat/shared-error-handling`. |

Evidence labels follow the research docs: **Verified repository fact**, **Proposed interpretation**, **Unresolved**. Everything not labelled otherwise is **Proposed interpretation**.

## 2. Scope and non-goals

**In scope:** transport- and database-independent domain contracts for curriculum, items/item versions, assessment sessions/responses/scores, diagnostic results/hypotheses/evidence links, mastery records and interventions; identifiers; relationships and cardinality; invariants; lifecycle states; a sketch of the API envelope, error shape and candidate endpoints.

**Non-goals:**

- No SQL schema, migrations, ORM models, indexes or Pydantic code. Persistence design needs its own review ([DATA_MODEL.md](DATA_MODEL.md)).
- No scoring formula, evidence threshold, confidence number, mastery rule or delay interval. All are **TBD — teacher-adjudicated** ([DIAGNOSTIC_ENGINE.md](DIAGNOSTIC_ENGINE.md), blueprint §16).
- No identity, consent, tutor/batch, privacy-request or audit contracts beyond the opaque references needed here.
- No new curriculum nodes, misconception IDs, objectives or item content. Existing IDs are reused verbatim.
- No change to `backend/app/domain/diagnosis.py`. Section 10 records how it differs.

Domain contracts are plain value shapes in the style of the existing dataclasses ([ARCHITECTURE.md](ARCHITECTURE.md): domain rules independent of HTTP, DB and model provider). An API layer may serialize them; the API sketch in Section 11 is secondary.

## 3. Conventions

### 3.1 Identifiers

| Kind | Format | Source | Status |
| --- | --- | --- | --- |
| Concept node | `P1`–`P4`, `T1`–`T4` | [Curriculum research](research/HSC_PHYSICS_CURRICULUM_RESEARCH.md) | Reused verbatim; see conflict C1 |
| Learning objective | `LO-<node>-<nn>`, e.g. `LO-T2-01` | [Blueprint §6](research/MECHANICS_ASSESSMENT_BLUEPRINT_V1.md) | Reused; provisional placeholders |
| Misconception | `MEC-<node>-<nnn>`, `MEC-P1-001` … `MEC-T4-002` | [Taxonomy v1](research/MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) | Reused; owned by Zeem's misconception library |
| Item | `ITM-<paper>-<node>-<nnnn>`, e.g. `ITM-PHY1-T2-0001` | [Item spec §3](research/ASSESSMENT_ITEM_SPECIFICATION_V1.md) | Reused |
| Item family | `FAM-<node>-<SLUG>`, e.g. `FAM-T2-HORIZ-PULL` | Spec §11 / benchmark placeholders | Format inferred from placeholders; proposed |
| Benchmark case | `SDB-MEC-<nn>` | [Benchmark §4](research/SYNTHETIC_DIAGNOSTIC_BENCHMARK_V1.md) | Reused (test fixtures only) |
| Curriculum version | `CURV-<authority>-<year>-<subject>`, e.g. `CURV-NCTB-2012-PHY` | New | Proposed |
| Subject / paper | `PHY` / `PHY1` (`PHY1` matches the `ITM-PHY1-*` prefix) | New | Proposed |
| Chapter / topic | `PHY1-CH04` / `PHY1-CH04-TP01` | New | Proposed |
| Runtime records (session, response, score, result, hypothesis, evidence link, mastery record, assignment, review) | Opaque server-generated ID (e.g. UUID) | New | Proposed |
| Learner reference | Opaque `learner_id` issued by the identity module | New | Proposed |

Rules: content IDs are human-readable, permanently unique and never reused for a different meaning after rejection, merge or retirement (spec §3, taxonomy). Runtime IDs never encode student names, contact details, school or board roll numbers.

### 3.2 Versioning

- **Item versions:** string `item_version` matching `^v\d+\.\d+\.\d+(-[0-9A-Za-z.-]+)?$` (spec examples `v1.0.0`, `v0.1.0-draft`, `v0.0.0-placeholder`). Bump rules are spec §18: pre-exposure draft edits change only the pre-release tag; editorial/accessibility changes bump **minor**; semantic changes (stem assumptions, numbers, axis conventions, diagrams, option meanings, `correct_answer`, `distractor_rationales`, `diagnostic_hypothesis_ids`, suitability) bump **major**. Spec defines no patch use; patch stays `0` until agreed (Q-Z6).
- **Other versioned content** (curriculum version, assessment definition, intervention resource, scoring/diagnostic/mastery rule sets) uses the same string pattern unless Zeem prefers otherwise.
- **Contract version:** this document is `1.0.0-proposed`. Removing or renaming a field or enum value is breaking (major); adding an optional field or enum value is minor and must be tolerated by consumers.

### 3.3 Timestamps, enums, nullability

- Timestamps: ISO 8601 UTC with `Z`, e.g. `2026-12-04T09:30:00Z`; named `*_at`. Dates without time: `YYYY-MM-DD`.
- Enum values: lowercase `snake_case`. Display labels (e.g. taxonomy category names) are kept separately and verbatim.
- Field names: `snake_case`, matching the research docs exactly where they already exist.
- Required fields are never `null`. Optional fields may be absent or `null` with the same meaning. Lists default to `[]`, never `null`.
- Append-only histories are lists that may grow but whose existing entries never change.

### 3.4 Shared enums

**Error category** (`error_category`). Display labels are the nine exact taxonomy categories; the codes are a proposed mechanical `snake_case` rendering (no docs define codes yet — Q-Z3):

| Code | Display label (verbatim) |
| --- | --- |
| `conceptual_misconception` | Conceptual misconception |
| `missing_prerequisite_knowledge` | Missing prerequisite knowledge |
| `mathematical_algebraic_error` | Mathematical/algebraic error |
| `unit_conversion_error` | Unit-conversion error |
| `reading_language_misunderstanding` | Reading/language misunderstanding |
| `diagram_representation_misunderstanding` | Diagram/representation misunderstanding |
| `careless_execution` | Careless execution |
| `guessing` | Guessing |
| `insufficient_evidence` | Insufficient evidence |

**Assessment stage** (`assessment_stage`, verbatim from blueprint §8): `prerequisite_check`, `initial_diagnostic`, `contrast_followup`, `competing_cause_probe`, `guided_repair`, `uncued_transfer`, `delayed_reassessment`.

**Hint/repair exposure** (`hint_or_repair_exposure`): `none`, `neutral_clarification`, `prerequisite_supplied`, `hint_shown`, `worked_example_shown`, `repair_assigned`, `repair_completed`. See conflict C5 for how this merges blueprint and benchmark values.

**Evidence partition** (`evidence_partition`, benchmark §5): `baseline`, `post_intervention`. Derived, never entered by hand (invariant I-14).

## 4. Curriculum contract (#4)

Hierarchy: `CurriculumVersion 1—* Subject 1—* Paper 1—* Chapter 1—* Topic 1—* ConceptNode`. A concept node belongs to exactly one topic (Q-T4 if a node spans chapters). Official anchors are stored separately from proposed decompositions.

### 4.1 CurriculumVersion

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `curriculum_version_id` | string | yes | e.g. `CURV-NCTB-2012-PHY` |
| `authority` | string | yes | e.g. `NCTB` |
| `title` | string | yes | e.g. "National Curriculum 2012: Physics, classes XI–XII" |
| `source_ref` | string | yes | Research source ID, e.g. `S2` |
| `version_label` | string | yes | As printed; exact issue date may be unknown |
| `applicability_notes` | string | yes | Board, exam year, regular vs rearranged syllabus. Currently **Unresolved** (S3) |
| `textbook_edition` | string | no | Absent until verified |
| `status` | enum | yes | `provisional`, `verified`, `retired` |

### 4.2 Subject, Paper, Chapter, Topic

All four share: `*_id` (string, required), `title` (string, required), parent ID (required except Subject→CurriculumVersion), `order` (int, required, unique within parent), `official_anchor` (object, optional; see 4.3). Chapter adds `chapter_number` (int, as in S2: 1 Physical world/measurement … 10 Ideal gas/kinetic theory). Topic is a reviewable grouping inside a chapter, not an official NCTB unit.

### 4.3 ConceptNode

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `concept_node_id` | string | yes | `P1`–`T4` for the current slice |
| `label` | string | yes | Verbatim, e.g. "Resultant and inertia" |
| `node_role` | enum | yes | `prerequisite_check` (P*) or `diagnostic_target` (T*) |
| `topic_id` | string | yes | Exactly one parent topic |
| `learning_focus` | string | yes | Proposed objective text from research/blueprint |
| `official_anchor` | object | yes | `{source_ref, chapter_number, outcome_numbers[], viewer_page, printed_page}`; label **Officially verified** applies only to these fields |
| `scope_notes` | string | no | Idealizations/exclusions (straight-line, constant mass, inertial frame) |
| `review_status` | enum | yes | `unreviewed`, `accepted`, `refine`, `split`, `narrowed`, `rejected_or_deferred` (blueprint §6 dispositions) |
| `superseded_by` | string[] | no | Set when a node is split/merged; the old ID stays readable |

### 4.4 PrerequisiteEdge

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `from_node_id` | string | yes | The prerequisite |
| `to_node_id` | string | yes | The dependent node |
| `rationale` | string | yes | Why the dependency is proposed |
| `review_status` | enum | yes | Same values as ConceptNode |

Only **direct** edges are stored; transitive prerequisites are derived. The graph must be acyclic.

### 4.5 LearningObjective

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `learning_objective_id` | string | yes | Bare ID, e.g. `LO-T2-01` (conflict C3) |
| `concept_node_id` | string | yes | One owning node |
| `text` | string | yes | Proposed wording |
| `is_placeholder` | bool | yes | `true` for every current `LO-*`; never presented as an NCTB code |
| `official_anchor` | object | yes | As in 4.3 |
| `review_disposition` | enum | yes | `pending`, `accept`, `refine_wording_or_boundaries`, `split_node`, `narrow_scope`, `reject_or_defer` |

### 4.6 Misconception reference (owned by Zeem)

This contract fixes only the fields other modules reference; the catalogue itself belongs to `feat/misconception-library`.

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `misconception_id` | string | yes | `MEC-*`; never reused |
| `concept_node_ids` | string[] | yes | ≥1. Every v1 entry has exactly one node; the list allows later cross-node entries |
| `title` | string | yes | Verbatim taxonomy heading |
| `status` | enum | yes | `provisional`, `teacher_reviewed`, `rejected`, `merged`, `retired` (proposed; Q-Z2) |
| `merged_into` | string | no | Required when `status = merged` |

**Implemented catalogue (`feat/misconception-library`):** `backend/app/domain/misconceptions.py` implements immutable `MisconceptionRecord` and `MisconceptionCatalogue` (`MECHANICS_MISCONCEPTION_CATALOGUE`) seeded verbatim from [Taxonomy v1](research/MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) with all 12 entries (`status = provisional`, `merged_into = null`, one node in `P1`–`T4`), deterministic `misconception_id` ordering, `get()` / `for_node()` lookups, and `ValidationError` / `ConflictError` / `NotFoundError` enforcement. Lifecycle status values and `merged_into` semantics remain **Proposed (Q-Z2)**; no status-transition workflow, teacher review action, empirical prevalence claim, or `items.py` integration is implemented here.

### 4.7 Seed data for the current slice (#7)

Seed exactly these nodes and direct edges; all `review_status = unreviewed`, all objectives `is_placeholder = true`. Chapter mapping is from the research node table.

| Node | Label | Role | Chapter | Objective | Misconceptions | Direct prerequisites |
| --- | --- | --- | --- | --- | --- | --- |
| `P1` | Units and quantities | prerequisite_check | 1 | `LO-P1-01` | `MEC-P1-001` | — |
| `P2` | Directed quantities | prerequisite_check | 2 | `LO-P2-01` | `MEC-P2-001` | `P1` |
| `P3` | Motion quantities | prerequisite_check | 3 | `LO-P3-01` | `MEC-P3-001` | `P2` |
| `P4` | Motion graphs | prerequisite_check | 3 | `LO-P4-01` | `MEC-P4-001` | `P3` |
| `T1` | Object and interactions | diagnostic_target | 4 | `LO-T1-01` | `MEC-T1-001`, `MEC-T1-002` | `P2` |
| `T2` | Resultant and inertia | diagnostic_target | 4 | `LO-T2-01` | `MEC-T2-001`, `MEC-T2-002` | `P3`, `P4`, `T1` |
| `T3` | Force and acceleration | diagnostic_target | 4 | `LO-T3-01` | `MEC-T3-001`, `MEC-T3-002` | `T2` |
| `T4` | Interaction pairs | diagnostic_target | 4 | `LO-T4-01` | `MEC-T4-001`, `MEC-T4-002` | `T1`, `T2` |

Topic IDs, subject/paper/chapter titles beyond the S2 chapter names, and whether P1–P4 need their own topics are for #4/#7 to propose (Q-Z5).

## 5. Item (question) contract (#5, #6)

An `Item` is the stable identity; an `ItemVersion` is an immutable authored state. All content lives on the version. Field names follow [ASSESSMENT_ITEM_SPECIFICATION_V1.md](research/ASSESSMENT_ITEM_SPECIFICATION_V1.md) exactly; this section adds types and cardinality only.

### 5.1 Item

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `item_id` | string | yes | Never reused |
| `created_at` | timestamp | yes | |
| `versions` | ItemVersion[] | yes | ≥1; never deleted |

### 5.2 ItemVersion

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `item_id`, `item_version` | string | yes | Composite key; see 3.2 |
| `status` | enum | yes | `draft`, `in_review`, `pilot_only`, `approved`, `superseded`, `merged`, `rejected`, `retired` (spec §3) |
| `review_status` | enum | yes | `draft`, `subject_review`, `ambiguity_check`, `answer_key_verification`, `diagnostic_suitability_review`, `pilot`, `revision`, `approved_release`, `rejected`, `merged`, `retired` (spec §16; see C2) |
| `first_exposed_at` | timestamp | no | Set on first use in teacher adjudication, pilot or learner attempt; once set, content is immutable |
| `item_family_id` | string | yes | Required before diagnostic use (C4) |
| `curriculum_reference` | object | yes | `{source_ref, version_label, paper, chapter_number, outcome_numbers[], viewer_page, printed_page, applicability_status}`; `applicability_status` may be `unverified_pending_cohort_textbook_check` |
| `subject`, `paper`, `chapter_or_topic` | string | yes | Must agree with the hierarchy of `concept_node_ids` |
| `concept_node_ids` | string[] | yes | ≥1 ("linked concepts — multiple") |
| `learning_objective_ids` | string[] | yes | ≥1; each objective's node ∈ `concept_node_ids` |
| `prerequisite_node_ids` | string[] | yes | May be `[]`; may include transitive prerequisites |
| `stem` | string | yes | Must state body/system, axis, frame, straight-line/constant-mass, contacts and zero-resistance idealization where used |
| `response_format` | enum | yes | `single_select_mcq`, `multi_select`, `two_tier_selected_response`, `mcq_plus_constructed_reason`, `short_constructed_response`, `structured_inventory_or_labeling`, `diagram_annotation_with_text_equivalent` |
| `requires_constructed_reason` | bool | yes | `true` for `mcq_plus_constructed_reason` |
| `options` | Option[] | conditional | Required for selected-response formats and Part 1 of hybrids; `[]` otherwise |
| `correct_answer` | object | yes | `{selected_keys[], constructed_response_rubric}`; either part may be empty only where the format has no such part |
| `answer_rationale` | string | yes | "Explanation" in task #5 |
| `distractor_rationales` | DistractorRationale[] | yes | One per non-correct option or anticipated pattern |
| `diagnostic_hypothesis_ids` | string[] | yes | `MEC-*`; `[]` means the spec's `none` ("misconception tags — multiple") |
| `alternative_explanations` | string[] | yes | Must cover overlapping `MEC-*` and non-conceptual categories |
| `distinguishing_evidence` | string | yes | |
| `disconfirming_evidence` | string | yes | Includes ambiguity risks |
| `practice_suitability` | enum | yes | `unsuitable`, `suitable_for_guided_practice`, `suitable_for_independent_transfer`, `suitable_for_delayed_reassessment`, `restricted_held_out` |
| `diagnostic_suitability` | enum | yes | `unsuitable`, `prerequisite_screening_only`, `requires_companion_contrast_or_reason`, `suitable_as_contrast_probe`, `diagnostic_candidate_after_review` |
| `suitability_notes` | string | no | Exclusion conditions, e.g. "never use post-hint attempts" (C7) |
| `difficulty` | enum | yes | `foundational`, `core`, `challenging`; always uncalibrated |
| `cognitive_demand` | enum | yes | Spec §14 values |
| `accessibility_notes`, `language_notes`, `representation_notes` | string | yes | |
| `author` | object | yes | `{handle, role, created_at, llm_assisted: bool}` |
| `reviewer` | object | yes | `{reviewer_ref, qualification_summary}` or `{reviewer_ref: "pending_qualified_review"}` |
| `review_history` | ReviewEntry[] | yes | Append-only: `{date, reviewer_role, reviewer_ref, stage, disposition, notes}`; disposition ∈ `pass`, `revision_requested`, `narrowed`, `rejected`, `unresolved` |
| `revision_history` | RevisionEntry[] | yes | Append-only: `{item_version, date, editor, change_type, summary, mappings_changed: bool, merged_from[], superseded_by}`; `change_type` ∈ `initial`, `pre_exposure_draft`, `editorial`, `semantic` |
| `content_rights_or_source_notes` | string | yes | |

**Option:** `{key: string (stable, e.g. "A", "1A"), text: string, visual_label?: string, role: "correct_answer" | "distractor"}`. Keys are permanent identifiers; display order is not.

**DistractorRationale:** `{option_or_pattern_id, plausible_reasoning, candidate_misconception_ids: string[], candidate_error_categories: error_category[], scientific_invalidation, differentiation: "conflated" | "differentiating", differentiation_note}`. One distractor may link several hypotheses; this replaces the prototype's one-option-one-string map.

### 5.3 ItemFamily

`{item_family_id, concept_node_ids[], description, family_basis}` where `family_basis` records the shared scenario/diagram/structure/cue (blueprint §7). Family membership is the unit of evidence independence: several responses in one family count as one dependent source.

### 5.4 Item lifecycle

```
draft ─► in_review ─► pilot_only ─► approved ─► superseded | retired
   │          │            │
   └──────────┴────────────┴─► rejected | merged
```

Only `approved`, or `pilot_only` with recorded consent and earlier gates passed, may be presented to learners. `superseded`, `merged`, `rejected` and `retired` versions remain readable forever with reason and target. Re-keying or re-mapping an item never mutates past responses or results; it creates a new version and, if historical results must be recomputed, a new diagnostic result with `supersedes_result_id` (Section 7).

## 6. Assessment contract

### 6.1 AssessmentDefinitionVersion

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `assessment_id`, `assessment_version` | string | yes | Composite key |
| `title`, `purpose` | string | yes | |
| `concept_node_ids` | string[] | yes | ≥1 |
| `item_slots` | Slot[] | yes | `{order, item_id, item_version, assessment_stage}`; versions are pinned, never "latest" |
| `status` | enum | yes | `draft`, `approved`, `retired` |

Adaptive or follow-up selection (blueprint stages 3–4) is **Unresolved**; when introduced, the selected item version is still pinned on the response.

### 6.2 AssessmentSession

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `session_id` | id | yes | Opaque |
| `learner_id` | id | yes | Opaque; no name, email, phone, school or roll number |
| `assessment_id`, `assessment_version` | string | yes | |
| `status` | enum | yes | `in_progress` → `completed` or `abandoned` |
| `started_at` | timestamp | yes | |
| `ended_at` | timestamp | no | Required when not `in_progress` |
| `context` | enum | yes | `synthetic_fixture`, `teacher_adjudication`, `pilot`, `learner` |

### 6.3 Response (raw observation)

Immutable once submitted. Holds only what was observed, never a judgment.

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `response_id` | id | yes | |
| `session_id` | id | yes | |
| `item_id`, `item_version` | string | yes | Exact version presented |
| `sequence_number` | int | yes | Order within session |
| `assessment_stage` | enum | yes | Section 3.4 |
| `hint_or_repair_exposure` | enum | yes | Section 3.4 |
| `exposure_resource_ref` | object | no | `{resource_id, resource_version}` when exposure involved a resource |
| `intervention_assignment_id` | id | no | Required for `guided_repair`, `uncued_transfer`, `delayed_reassessment` |
| `response_state` | enum | yes | `answered`, `skipped`, `timed_out` |
| `selected_option_keys` | string[] | yes | `[]` when skipped/timed out or format has none |
| `constructed_response` | object | no | `{text, state}`; `state` ∈ `provided`, `blank`. Absent when not requested |
| `structured_entries` | object[] | no | Inventory/labeling entries, e.g. `{source, recipient, direction}` |
| `self_reported_uncertainty` | bool | yes | `true` when learner chose "unsure/guessed" |
| `presented_at`, `submitted_at` | timestamp | yes / no | `submitted_at` absent for `skipped` without submission |

`item_family_id` and suitability are read from the referenced immutable version, not copied.

**Implemented subset — diagnostic evidence v1.** `backend/app/domain/diagnostic_evidence.py` is an in-memory observation, not the complete session `Response` or a persistence schema. `ItemProvenance.from_item` projects the pinned version's ID, version, family, format and nodes for both parts without copying the item, key or rubric. Synthetic fixtures can supply placeholder provenance directly; this does not verify an authored item exists.

`DiagnosticEvidence` keeps Part 1 keys independent of Part 2 text. For an answered `mcq_plus_constructed_reason`, record `provided` (verbatim text), `blank` (explicit blank) or `missing` (requested but no capture); `None` is not a substitute for a missing requested part. This local `missing` distinction extends the proposed two-state capture above for benchmark §7. `skipped` and `timed_out` describe the whole response. Only an explicit learner report sets `self_reported_uncertainty`; false does not establish certainty. Correctness, contradiction and irrelevance are not raw states (C11).

`ExposureContext` retains stage and hint/repair exposure separately (C5), with assignment linkage for repair, transfer and delayed stages. The two baseline fixtures use `initial_diagnostic` + `none`; even uncued transfer with `none` retains its later stage. No partition is assigned, no baseline is rewritten and no scoring or interpretation is implemented. The [benchmark](research/SYNTHETIC_DIAGNOSTIC_BENCHMARK_V1.md) remains provisional pending qualified Physics teacher review and blinded adjudication.

**Explicit pinned validation.** Construction checks raw shape, state and key cardinality without looking up an item. Call `validate_evidence_against_item(evidence, item)` separately with the authoritative `ItemVersion`. It compares the ID, version, family, format and ordered concept-node tuple, then requires distinct selections drawn from that version's `Option.key` values. Options can change across revisions; neither display text nor position establishes a key. Success returns `None`; mismatches raise a safe `ValidationError`. This does not establish the source's authority, check correctness, interpret reasoning or score the response.

`IdentifiedDiagnosticEvidence(response_id, evidence)` binds a caller-supplied, nonblank, whitespace-free reference to an immutable raw observation without changing `DiagnosticEvidence`. The wrapper does not establish database identity, uniqueness, ownership, learner identity or persistence.

### 6.4 Score (separate from observation)

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `score_id` | id | yes | |
| `response_id` | id | yes | Several scores per response allowed (re-scoring); newest does not delete older |
| `scoring_rule_version` | string | yes | |
| `selected_response_outcome` | enum | yes | `matches_key`, `does_not_match_key`, `not_applicable`, `no_response` |
| `reasoning_assessment` | enum | yes | `not_applicable`, `missing`, `blank`, `compatible`, `contradictory`, `irrelevant`, `pending_review` |
| `scored_by` | enum | yes | `rule`, `teacher`. An LLM is never the scorer of record (Q-Z7) |
| `scored_at` | timestamp | yes | |

`skipped` and `timed_out` responses always score `no_response`; they are missing evidence, not wrong answers.

**Implemented subset — explicit assessment v1.** `DiagnosticAssessment` in `backend/app/domain/diagnostic_assessment.py` records externally supplied `selected_response_outcome` and `reasoning_assessment` against a response ID and exact item ID/version. It neither runs pinned validation nor compares keys, reads reasoning or produces an interpretation. `matches_key` can coexist with `contradictory` (scientifically incompatible); `does_not_match_key` can coexist with `compatible`.

The in-memory subset adds `not_assessed` (no judgment supplied) for either component and `unclear` (reasoning not interpretable enough to decide). Neither means incorrect or incompatible. `not_applicable`, `no_response`, `missing`, `blank`, `irrelevant` and `pending_review` retain their separate meanings where applicable. Overall `status` (`not_assessed`, `pending_review`, `assessed`) is supplied, not inferred. No lifecycle or cross-field status rules are agreed.

Optional `scored_by` records only `rule` or `teacher`; omission asserts no source. It does not establish approval. This is not the persistent `Score` above: identity resolution, version authority, source attribution per component, rule and timestamp tracking, review policy (Q-Z7) and teacher adjudication remain open. Manual examples cannot supply the four missing option mappings for `SDB-MEC-03`/`05`.

**Explicit response pinning.** After construction, `validate_assessment_against_evidence(assessment, evidence, item)` checks the assessment against the wrapper's response ID and the supplied item's ID and version. It delegates raw provenance and option membership to section 6.3's pinned validator. Even identical submissions on one version require matching response references. Success returns `None`; mismatches raise field-specific `ValidationError`. The caller remains responsible for authoritative bindings. This check neither resolves references nor verifies or changes judgments.

## 7. Diagnostic result contract

**Implementation status — immutable in-memory subset.** `backend/app/domain/diagnostic_interpretation.py` records supplied `ConceptDiagnosis` values in a `DiagnosticInterpretation` for one explicit partition. It preserves abstention, competing hypotheses, prerequisite flags, next-step references and separate supporting, contradicting and contextual links. It neither consumes raw observations nor chooses statuses. A review candidate is not approval; `no_detected_gap` is not mastery.

Constructors check structure, Mechanics nodes and catalogue membership. Callers must supply safe metadata, never learner text in link notes. Response, score, competitor, action and template references are not resolved. Future integration must derive and verify the partition from linked exposure (§3.4, I-14), resolve identities and pinned versions, and handle storage and history. The full `DiagnosticResult` and `TeacherReview` below remain proposed. Family independence, evidence rules, confidence and mastery require separate design and teacher adjudication.

Results are derived, append-only snapshots. A new evaluation never edits an old result; it creates a new one that may point to `supersedes_result_id`.

### 7.1 DiagnosticResult

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `result_id` | id | yes | |
| `learner_id` | id | yes | |
| `session_ids` | id[] | yes | ≥1 |
| `evidence_partition` | enum | yes | `baseline` or `post_intervention`; one partition per result |
| `diagnostic_rule_version` | string | yes | |
| `created_at` | timestamp | yes | |
| `supersedes_result_id` | id | no | With `reevaluation_reason` (required when set) |
| `concept_diagnoses` | ConceptDiagnosis[] | yes | One per assessed node |

### 7.2 ConceptDiagnosis

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `concept_node_id` | string | yes | |
| `outcome_status` | enum | yes | See table below |
| `hypotheses` | Hypothesis[] | yes | May be `[]` |
| `prerequisite_flags` | object[] | yes | `{concept_node_id, status: "failed" \| "unverified"}` |
| `next_step` | object | no | `{kind: "follow_up_item" \| "prerequisite_check" \| "teacher_review" \| "intervention", ref}` |
| `learner_message_key` | string | no | Reviewed message template; never a raw hypothesis label |

**Proposed `outcome_status` values** (reconciles prototype, [DIAGNOSTIC_ENGINE.md](DIAGNOSTIC_ENGINE.md) and benchmark §6; see C6):

| Code | DIAGNOSTIC_ENGINE outcome | Prototype status | Meaning |
| --- | --- | --- | --- |
| `insufficient_evidence` | Insufficient evidence | `insufficient_evidence` | No justified claim; always allowed |
| `mixed_evidence` | Multiple plausible explanations | `mixed_evidence` | Competing hypotheses or conflicting observations unseparated; benchmark alias `multiple_plausible_explanations` |
| `tentative_hypothesis` | Tentative hypothesis | — | Partial pattern; residual ambiguity |
| `pattern_supported_for_review` | Supported hypothesis | `pattern_supported_for_review` | Candidate favoured by non-duplicate pre-repair evidence; **pending teacher review, never a learner fact** |
| `no_detected_gap` | No detected gap in tested concept | — | Usable contrasting evidence without an error hypothesis; **not mastery** |

The rules that select a status are Zeem's `feat/diagnostic-evidence-rules` and remain teacher-adjudicated. No numeric threshold belongs in this contract.

### 7.3 Hypothesis

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `hypothesis_record_id` | id | yes | |
| `error_category` | enum | yes | Section 3.4 |
| `misconception_id` | string | conditional | Required iff `error_category = conceptual_misconception` |
| `status` | enum | yes | `candidate`, `tentative`, `supported_for_review`, `weakened`, `withheld` |
| `competing_hypothesis_record_ids` | id[] | yes | Overlaps such as `MEC-T1-002`/`MEC-T2-001`/`MEC-T3-001` |
| `confidence_band` | enum | no | **Values TBD — teacher-adjudicated.** Absent until approved. Never a raw ratio |
| `evidence_links` | EvidenceLink[] | yes | ≥1 |
| `teacher_reviews` | TeacherReview[] | yes | Append-only; may be `[]` |

### 7.4 EvidenceLink

`{response_id, score_id?, role: "supporting" | "contradicting" | "context", note?}`. `context` covers prerequisite checks and neutral clarifications that bear on interpretation without supporting either side. Every link resolves to an exact `item_id` + `item_version` through its response.

### 7.5 TeacherReview

`{review_id, reviewer_ref, reviewed_at, disposition, rationale}` with `disposition` ∈ `accepted`, `rejected`, `narrowed`, `needs_more_evidence`, `unresolved` (taxonomy: "reject, narrow, request evidence or mark unresolved"). Overrides are preserved, never overwritten.

## 8. Mastery contract (semantics not approved)

Only the record shape is proposed. What a mastery state means, how it changes and which evidence suffices are **Unresolved** ([DECISIONS.md](DECISIONS.md) DEC-006; blueprint §8 non-mastery guarantee).

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `mastery_record_id` | id | yes | |
| `learner_id` | id | yes | |
| `concept_node_id` | string | yes | |
| `mastery_state` | enum | yes | **Values TBD.** The only proposed constraint: an `insufficient_evidence` (not yet determinable) state exists and is the default |
| `evidence_window` | enum | yes | `short_term` or `delayed_retention` (kept separate per DIAGNOSTIC_ENGINE) |
| `mastery_rule_version` | string | yes | |
| `evidence_response_ids` | id[] | yes | ≥1 for any non-default state |
| `source` | enum | yes | `rule`, `teacher_override` |
| `recorded_at` | timestamp | yes | |
| `supersedes_record_id` | id | no | History is append-only |

A diagnostic outcome (`no_detected_gap`) or a single correct transfer response never writes a mastery state by itself.

## 9. Intervention contract (semantics not approved)

### 9.1 InterventionResource (versioned content)

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `resource_id`, `resource_version` | string | yes | ID format TBD (Q-Z5); version per 3.2 |
| `intervention_step` | enum | yes | `explanation`, `visual_analogy`, `guided_reasoning`, `practice_pattern`, `independent_transfer`, `delayed_reassessment` (taxonomy six-step pattern) |
| `concept_node_ids` | string[] | yes | ≥1 |
| `misconception_ids` | string[] | yes | May be `[]` for prerequisite/general repair |
| `learning_objective_ids` | string[] | yes | |
| `linked_item_refs` | object[] | yes | `{item_id, item_version}` for practice/transfer/delayed items; transfer items from a different family |
| `status` | enum | yes | `draft`, `in_review`, `approved`, `retired` |
| `review_history` | ReviewEntry[] | yes | Same shape as items |
| `llm_assisted` | bool | yes | LLM drafts need grounding/validation and human approval |

### 9.2 InterventionAssignment

| Field | Type | Req | Constraints / notes |
| --- | --- | --- | --- |
| `assignment_id` | id | yes | |
| `learner_id` | id | yes | |
| `resource_id`, `resource_version` | string | yes | |
| `trigger` | object | yes | `{kind: "diagnostic_result" \| "tutor" \| "teacher", result_id?, hypothesis_record_id?}` |
| `assigned_by_ref` | id | no | Tutor/teacher reference when not rule-triggered |
| `status` | enum | yes | `assigned` → `started` → `completed`, or `abandoned` (semantics **Unresolved**) |
| `assigned_at`, `started_at`, `completed_at` | timestamp | yes / no / no | |
| `transfer_session_id` | id | no | Uncued transfer session |
| `delayed_reassessment_due_at` | timestamp | no | Interval **Unresolved**; missing follow-up is recorded, never scored as failure |

Completing an assignment is outcome evidence, not proof of the original hypothesis or of mastery.

## 10. Prototype mapping (`backend/app/domain/diagnosis.py`)

**Verified repository fact:** the prototype defines `QuestionItem`, `StudentAttempt`, `DiagnosisResult` and `diagnose()` with unvalidated defaults `minimum_questions=2`, `minimum_evidence_ratio=0.67`. This contract does not change it.

| Prototype | Contract | Difference |
| --- | --- | --- |
| `QuestionItem.question_id` | `item_id` + `item_version` | Prototype has no version; attempts cannot reference an exact version |
| `QuestionItem.concept_id` (one; e.g. `newtons_first_law`) | `concept_node_ids` (≥1; `P1`–`T4`) | Single vs multiple; sample IDs are not node IDs |
| `misconception_by_option: dict[str, str]` | `distractor_rationales[].candidate_misconception_ids[]` + `candidate_error_categories[]`; `diagnostic_hypothesis_ids` | One option → one string vs one option → several candidates and non-conceptual causes; sample strings (`motion_requires_continuous_force`) are not `MEC-*` IDs |
| — | `item_family_id`, suitability, `status` | Absent in prototype |
| `StudentAttempt(question_id, selected_option)` | `Response` | Prototype lacks version, session, stage, exposure, response state, constructed reasoning, uncertainty |
| `DiagnosisResult.concept_id` | `ConceptDiagnosis.concept_node_id` | |
| `DiagnosisResult.status` | `outcome_status` | Prototype values kept as codes; contract adds `tentative_hypothesis`, `no_detected_gap` |
| `DiagnosisResult.possible_misconception` | `Hypothesis.misconception_id` | Prototype emits one per result; contract allows several with competing links |
| `supporting_questions` (distinct `question_id`s) | Count of `supporting` evidence links by distinct `item_family_id` | Prototype double-counts renumbered duplicates (benchmark `SDB-MEC-09`) |
| `evidence_ratio` | Not in contract | Not calibrated confidence; may appear only in an internal rule trace labelled uncalibrated |

## 11. API sketch (proposal; Zeem owns shared error handling)

### 11.1 Envelope

Success: `{"data": <payload>, "meta": {"request_id": "...", "contract_version": "1.0.0-proposed"}}`. Lists add `meta.next_cursor`; page size is bounded.

Error, aligned to the categories in [API_CONTRACTS.md](API_CONTRACTS.md):

```json
{"error": {"code": "conflict", "message": "Safe, non-identifying text", "details": [{"field": "item_version", "issue": "immutable_after_exposure"}], "trace_id": "..."}}
```

| `code` | API_CONTRACTS category | Suggested HTTP |
| --- | --- | --- |
| `validation_error` | Validation | 422 |
| `unauthenticated` | Unauthenticated | 401 |
| `forbidden` | Forbidden | 403 |
| `not_found` | Not found | 404 |
| `conflict` | Conflict/invalid transition | 409 |
| `rate_limited` | Rate limit | 429 |
| `dependency_failure` | Dependency failure | 503 |
| `internal_error` | Safe internal error with trace identifier | 500 |

Messages never echo student response text or personal data.

**Layer boundary (`feat/shared-error-handling`, proposed for Q-Z11):**

- **Domain layer (`backend/app/domain/errors.py`):** owns `validation_error` (`ValidationError`, mapped to HTTP `422`), `conflict` (`ConflictError`, mapped to HTTP `409`), and `not_found` (`NotFoundError`, mapped to HTTP `404`). Domain exceptions expose `code`, a safe human-readable `message`, and optional immutable `details` (`[{field?, issue}]`) via `to_dict()`, without generating HTTP status codes or `trace_id`. `ValidationError` inherits from both `DomainError` and `ValueError` so existing `curriculum.py` and `items.py` callers remain compatible during migration; callers handling both must catch `DomainError` before `ValueError`.
- **API / application layer (outside `app.domain`):** owns `unauthenticated` (`401`), `forbidden` (`403`), `rate_limited` (`429`), `dependency_failure` (`503`), and `internal_error` (`500`). The future API layer generates `trace_id`, maps `DomainError` subclasses to HTTP status codes, and wraps `err.to_dict()` into `{"error": {**err.to_dict(), "trace_id": ...}}`.

### 11.2 Candidate endpoints

Prefix `/api/v1`. Shapes only; auth, rate limits and idempotency per endpoint are still to be documented as API_CONTRACTS requires.

| Method and path | Returns / accepts | Notes |
| --- | --- | --- |
| `GET /curriculum/versions/{id}/concept-nodes` | ConceptNode[] with edges | Read-only |
| `GET /concept-nodes/{concept_node_id}` | ConceptNode, objectives, misconception refs | |
| `GET /items/{item_id}/versions/{item_version}` | Learner view of ItemVersion | Learner view omits key, rationales and hypothesis mappings |
| `POST /assessment-sessions` | AssessmentSession | Pins `assessment_version` |
| `GET /assessment-sessions/{id}/next-item` | Item slot + learner view | |
| `POST /assessment-sessions/{id}/responses` | Response | Idempotency key required; `conflict` if session not `in_progress` |
| `POST /assessment-sessions/{id}/complete` | AssessmentSession | `conflict` on invalid transition |
| `GET /diagnostic-results/{id}` | DiagnosticResult | Learner view uses reviewed messages, not raw labels |
| `POST /diagnostic-results/{id}/hypotheses/{hid}/reviews` | TeacherReview | Teacher role only |
| `GET /learners/{learner_id}/mastery` | MasteryRecord[] | Semantics unresolved |
| `POST /intervention-assignments` / `PATCH .../{id}` | InterventionAssignment | Status transitions validated |

## 12. Relationship overview

```mermaid
erDiagram
    CURRICULUM_VERSION ||--|{ SUBJECT : contains
    SUBJECT ||--|{ PAPER : contains
    PAPER ||--|{ CHAPTER : contains
    CHAPTER ||--|{ TOPIC : contains
    TOPIC ||--|{ CONCEPT_NODE : contains
    CONCEPT_NODE ||--o{ PREREQUISITE_EDGE : "is prerequisite in"
    CONCEPT_NODE ||--o{ LEARNING_OBJECTIVE : has
    CONCEPT_NODE }|--o{ MISCONCEPTION : "linked to"
    ITEM ||--|{ ITEM_VERSION : "versioned as"
    ITEM_FAMILY ||--|{ ITEM_VERSION : groups
    ITEM_VERSION }o--|{ CONCEPT_NODE : tags
    ITEM_VERSION }o--|{ LEARNING_OBJECTIVE : targets
    ITEM_VERSION }o--o{ MISCONCEPTION : "may inform"
    ITEM_VERSION ||--o{ OPTION : offers
    ASSESSMENT_DEFINITION_VERSION }o--|{ ITEM_VERSION : "pins slots"
    ASSESSMENT_DEFINITION_VERSION ||--o{ ASSESSMENT_SESSION : "instantiated as"
    ASSESSMENT_SESSION ||--o{ RESPONSE : records
    ITEM_VERSION ||--o{ RESPONSE : "answered as"
    RESPONSE ||--o{ SCORE : "scored by"
    DIAGNOSTIC_RESULT ||--|{ CONCEPT_DIAGNOSIS : contains
    CONCEPT_DIAGNOSIS ||--o{ HYPOTHESIS : proposes
    HYPOTHESIS ||--|{ EVIDENCE_LINK : "cites"
    EVIDENCE_LINK }o--|| RESPONSE : references
    HYPOTHESIS }o--o| MISCONCEPTION : names
    HYPOTHESIS ||--o{ TEACHER_REVIEW : "reviewed by"
    MASTERY_RECORD }o--|{ RESPONSE : "evidenced by"
    MASTERY_RECORD }o--|| CONCEPT_NODE : about
    INTERVENTION_RESOURCE }o--|{ CONCEPT_NODE : targets
    INTERVENTION_RESOURCE }o--o{ MISCONCEPTION : addresses
    INTERVENTION_ASSIGNMENT }o--|| INTERVENTION_RESOURCE : uses
    INTERVENTION_ASSIGNMENT }o--o| HYPOTHESIS : "triggered by"
```

Ownership: curriculum, items and assessment definitions belong to curriculum/content; sessions, responses and scores to assessment; results, hypotheses and evidence links to diagnosis; mastery and intervention to their modules. Cross-module access goes through application services, not shared tables ([ARCHITECTURE.md](ARCHITECTURE.md)).

## 13. Invariants for the test suite

- **I-1** Every content ID is unique and never reassigned after rejection, merge or retirement.
- **I-2** Prerequisite edges form a DAG; both ends exist in the same curriculum version; no self-edges.
- **I-3** Each concept node has exactly one topic; `node_role` matches the `P*`/`T*` prefix for the current slice.
- **I-4** Every `concept_node_ids`, `learning_objective_ids`, `prerequisite_node_ids`, `diagnostic_hypothesis_ids`, `candidate_misconception_ids` and `misconception_id` value resolves to an existing record.
- **I-5** Each item learning objective belongs to one of that item's concept nodes.
- **I-6** Selected-response formats have ≥2 options with unique keys and every `correct_answer.selected_keys` value is an option with `role = correct_answer`; every distractor has a rationale.
- **I-7** An item version with `first_exposed_at` set rejects any content change; changes create a new version whose bump class matches spec §18.
- **I-8** `item_version` matches the 3.2 pattern and is unique per `item_id`.
- **I-9** Only `approved` (or consented `pilot_only`) versions can be added to a session.
- **I-10** Every response references an existing exact `item_id` + `item_version`; responses are never updated or deleted by content changes.
- **I-11** `skipped`/`timed_out` responses score `no_response` and are never counted as wrong or as supporting evidence.
- **I-12** `blank`, `contradictory`, `irrelevant` and `missing` reasoning remain distinct values; `self_reported_uncertainty` is preserved.
- **I-13** Responses on `diagnostic_suitability = unsuitable` items never appear as `supporting` evidence.
- **I-14** `evidence_partition = baseline` only when every linked response has a pre-repair stage (`prerequisite_check`, `initial_diagnostic`, `contrast_followup`, `competing_cause_probe`) and exposure `none`, `neutral_clarification` or `prerequisite_supplied`.
- **I-15** Adding post-intervention responses never changes an existing baseline result; recomputation creates a new result with `supersedes_result_id` and `reevaluation_reason`.
- **I-16** `insufficient_evidence` is always a valid `outcome_status`, including when zero hypotheses exist.
- **I-17** A single selected-response observation with no reasoning or non-duplicate contrast never yields `pattern_supported_for_review` (benchmark `SDB-MEC-01`).
- **I-18** Several supporting responses from one `item_family_id` count as one source (benchmark `SDB-MEC-09`).
- **I-19** Every hypothesis has ≥1 evidence link; contradicting links are retained, never dropped.
- **I-20** `misconception_id` is present iff `error_category = conceptual_misconception`.
- **I-21** No `confidence_band`, threshold or ratio is emitted as calibrated confidence until approved.
- **I-22** `scored_by`, mastery `source` and teacher review fields never accept an LLM as the authority; keys are never set from LLM output.
- **I-23** Mastery records carry `mastery_rule_version` and ≥1 evidence response for any non-default state; history is append-only.
- **I-24** No contract record contains learner name, email, phone, school or roll number; error messages contain no response text.
- **I-25** All twelve benchmark cases `SDB-MEC-01`…`SDB-MEC-12` are expressible with these shapes without new fields.

## 14. Source conflicts and decisions

| # | Conflict | Decision in this proposal |
| --- | --- | --- |
| C1 | Curriculum research calls `P1`–`T4` "local research labels, not accepted content-model identifiers"; item spec and blueprint use them as `concept_node_ids`. | Reuse verbatim as `concept_node_id`. Global namespacing for later subjects is Q-Z1. |
| C2 | Item spec has both `status` (§3) and `review_status` (§16) with overlapping terminal values (`rejected`, `merged`, `retired`). | Keep both: `status` gates presentation; `review_status` tracks workflow stage. Terminal values must agree (Q-Z4). |
| C3 | Spec writes objective values with annotations (`"LO-T2-01 (provisional placeholder …)"`). | Store bare ID plus `is_placeholder: true`. |
| C4 | Spec §3 calls item family a "non-schema" authoring note; blueprint §7 and benchmark require `item_family_id` on items. | Make `item_family_id` a required field on ItemVersion before diagnostic use. Whether reclassifying an exposed version's family needs a new version is Q-Z8. |
| C5 | Exposure vocabularies differ: blueprint (none, neutral wording clarification, prerequisite supplied, hint shown, repair completed) vs benchmark (`none`, `hint_shown`, `worked_example_shown`, `repair_assigned`, `repair_completed`, `post_repair_uncued_transfer`, `delayed_reassessment`, plus `repair_and_hints_shown` in case 12 only). Benchmark folds neutral paraphrases into `none`. | Union of exposure-type values in 3.4; transfer/delayed moved to `assessment_stage` (blueprint enum) so stage and exposure stay orthogonal; `repair_and_hints_shown` is represented as `repair_completed` + `hint_shown` on separate responses. Neutral clarification counts as baseline but stays visible. |
| C6 | Outcome names differ: DIAGNOSTIC_ENGINE (prose), prototype (`mixed_evidence`, `pattern_supported_for_review`), benchmark (`multiple_plausible_explanations` used alongside `mixed_evidence`). | Use prototype codes where they exist; `mixed_evidence` canonical with `multiple_plausible_explanations` as documented alias; add `tentative_hypothesis` and `no_detected_gap`. Whether to split competing-hypotheses vs conflicting-evidence is Q-Z9. |
| C7 | Spec template uses `unsuitable_until_reviewed`, not in its own suitability lists. | Not an enum value; use `unsuitable` plus `suitability_notes` describing the candidate future role. |
| C8 | Spec calls `item_version` "semantic versioning" but examples carry a `v` prefix, which strict SemVer forbids. | Keep the `v` prefix as in every example; pattern in 3.2. |
| C9 | Research node table lists prerequisites transitively (e.g. T3: P1–P4, T1, T2); the sequencing sentence lists direct edges (T2 → T3). | Not a contradiction: store direct edges (4.7); the table equals their transitive closure. |
| C10 | Task wording says "question", "question type", "explanation", "misconception tags"; spec says item, `response_format`, `answer_rationale`, `diagnostic_hypothesis_ids`. | Spec names win; task terms map as noted in 5.2. |
| C11 | Benchmark response states mix observations (`skipped`, `blank`, `uncertain_guess`) and judgments (`contradictory`, `irrelevant`). | Observations on Response; judgments on Score. |

## 15. Open questions

### For Zeem (contract agreement)

- **Q-Z1** Concept node IDs: keep bare `P1`–`T4`, or namespace (e.g. `PHY1-T2`) before a second subject? A rename later is a breaking change.
- **Q-Z2** Misconception record status values and whether the library owns `merged_into`/`retired`.
- **Q-Z3** Accept `snake_case` codes for the nine taxonomy categories (3.4)?
- **Q-Z4** Keep both item `status` and `review_status`, or derive one from the other?
- **Q-Z5** ID formats for topic, chapter, curriculum version and intervention resource.
- **Q-Z6** Is patch version ever used for items (e.g. metadata-only fixes)?
- **Q-Z7** May an LLM *suggest* a `reasoning_assessment` for teacher confirmation, and how is that recorded?
- **Q-Z8** Does reclassifying an exposed item version into another family require a new version, or a separately versioned family assignment?
- **Q-Z9** `outcome_status`: one `mixed_evidence` value, or separate values for competing hypotheses vs conflicting evidence? Is `tentative_hypothesis` needed in v1?
- **Q-Z10** Hypothesis `status` values (7.3) vs the ConceptDiagnosis `outcome_status` — is per-hypothesis status needed, or only the node outcome?
- **Q-Z11** *(Proposed decision in `feat/shared-error-handling`)* Error envelope: use `error.code`, safe `message`, optional `details` (`[{field?, issue}]`) and API-layer `trace_id` as sketched; map `validation_error` to HTTP `422` (`conflict` → `409`, `not_found` → `404`). Domain exceptions (`ValidationError`, `ConflictError`, `NotFoundError`) stay framework-independent in `backend/app/domain/errors.py` with `ValidationError` preserving `ValueError` compatibility for migration; `unauthenticated`, `forbidden`, `rate_limited`, `dependency_failure` and `internal_error` remain in the API/application layer.
- **Q-Z12** Is one result per evidence partition acceptable, or should a result hold both partitions side by side?

### For a qualified Physics teacher reviewer

- **Q-T1** Which outcome statuses may ever be shown to a learner or tutor, and with what wording?
- **Q-T2** What evidence, by item family and stage, makes a hypothesis eligible for `pattern_supported_for_review`? (No threshold is proposed here.)
- **Q-T3** What do mastery states mean, what short-term and delayed evidence suffices, and what is the delayed reassessment interval?
- **Q-T4** Should any node span more than one chapter/topic, and should nodes be split (e.g. T1, T2)?
- **Q-T5** Are the direct prerequisite edges in 4.7 correct?
- **Q-T6** Does `prerequisite_supplied` (e.g. giving a conversion factor) still count as baseline evidence?
- **Q-T7** Which intervention steps require teacher-authored content rather than reviewed LLM drafts?

## 16. Acceptance checklist for this proposal

- [ ] Zeem records agreement or requested changes for every Q-Z item.
- [ ] Every reused ID and field name matches its source document verbatim.
- [ ] No numeric threshold, confidence value, mastery rule or delay interval is introduced.
- [ ] All twelve benchmark cases can be expressed with these shapes (I-25).
- [ ] Teacher-review items are tracked; mastery and intervention semantics remain marked unresolved.
