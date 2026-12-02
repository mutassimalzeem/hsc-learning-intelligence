# Mechanics Assessment Blueprint v1

Prepared 2 Dec 2026; grounded on [curriculum research](HSC_PHYSICS_CURRICULUM_RESEARCH.md) (commit `f3b6563`), [provisional Mechanics taxonomy v1](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) (commit `1432e1e`) and [Assessment Item Specification v1](ASSESSMENT_ITEM_SPECIFICATION_V1.md). **Proposed interpretation / Working hypothesis · Teacher review required · Validation unresolved.**

## 1. Purpose and status

This blueprint defines a provisional assessment design, evidence-collection structure and evaluation protocol for the proposed eight-node Bangladesh HSC Physics 1st Paper Mechanics slice (`P1`–`P4` prerequisite checks and `T1`–`T4` diagnostic targets).

Its purpose is to translate the curriculum crosswalk and 12 provisional misconception hypotheses into an operational design for **teacher review and blinded feasibility evaluation** before authoring a large item set or changing application code.

**Status and limits:**

- **Documentation-only proposal:** This blueprint does not implement scoring logic, diagnosis algorithms, database tables, API endpoints, frontend screens or LLM integrations.
- **No teacher approval or student validation:** Qualified Physics teacher review, curriculum/textbook verification, student testing, diagnostic accuracy and learning outcomes remain completely unvalidated.
- **No quotas or numerical thresholds:** This document establishes neither mandatory question-count quotas (such as 50–100 items) nor numerical diagnostic confidence thresholds.
- **No pilot authorization:** No student recruitment or learner data collection is authorized by this document; privacy, safeguarding, consent and content gates remain open per [PHASE_0_EXECUTION_PLAN.md](../PHASE_0_EXECUTION_PLAN.md).

## 2. Scope boundaries and unresolved curriculum applicability

### Provisional in-scope domain

Consistent with [HSC_PHYSICS_CURRICULUM_RESEARCH.md](HSC_PHYSICS_CURRICULUM_RESEARCH.md) and [CURRICULUM_AND_CONTENT.md](../CURRICULUM_AND_CONTENT.md), the first slice covers selected qualitative and introductory algebraic motion-and-force reasoning drawn from NCTB Physics 1st Paper (`S2`, National Curriculum 2012, viewer pp.30–32, Chapters 1–4):

- **Prerequisite checks (`P1`–`P4`):** units/quantities (`P1`), one-axis directed quantities (`P2`), motion quantities (`P3`) and simple motion graphs (`P4`).
- **Diagnostic targets (`T1`–`T4`):** object/system boundary and interaction inventories (`T1`), resultant and inertia (`T2`), force and acceleration at constant mass (`T3`) and interaction pairs (`T4`).
- **Required physical restrictions on candidate tasks:** straight-line (one-dimensional) motion, constant mass, explicitly stated inertial reference frame, explicitly named selected body and external contacts/forces, and explicitly stated idealized zero horizontal resistance wherever assumed.

### Explicit exclusions from this blueprint

Do not expand candidate items into any of the following without separate curriculum mapping, textbook verification and qualified teacher review:

- Complete coverage or completion of Chapters 1–4.
- Calculus derivations, derivatives/integrals in kinematics or second-law formulations, or general vector cross/dot products (noting that `S2` officially includes calculus in Chapters 2–4; therefore this introductory slice is **partial coverage** and must never be represented as fulfilling full official HSC outcomes).
- Two-dimensional projectiles, circular/centripetal motion, rotational dynamics, torque, angular momentum, linear momentum conservation/collisions, work/energy/power (Chapter 5), gravitation/fields (Chapter 6), structural properties/fluids (Chapter 7), periodic motion (Chapter 8), waves (Chapter 9) or ideal gases (Chapter 10).
- Friction, inclined planes, pulley chains or multi-body lift/contact systems without separate textbook-edition review.
- Practical-laboratory certification or formal board examination-format emulation.

### Unresolved curriculum and product applicability

| Open item | Current status | Required verification |
| --- | --- | --- |
| Pilot board, exam year and candidate status | Unresolved (`S3` distinguishes regular 2026 full syllabus vs irregular/improvement 2025 rearranged syllabus; 2027/2028 applicability unverified) | Confirm target pilot cohort and inspect current board notices (`P0-2`) |
| Approved textbook edition, errata and content rights | Unresolved (`S5` lists no Physics PDF; `S7` parsing incomplete) | Obtain lawful copy of the applicable approved textbook and record rights/errata |
| Assessment and explanation language | Unresolved (`Bangla`, `English` or bilingual) | Confirm pilot cohort medium and check Bangla scientific terminology with teacher without using garbled legacy-font PDF extractions |
| Qualified Physics reviewer availability | Unresolved | Identify qualified reviewer(s) and record review dispositions with permission |
| UI branding/level mismatch | Unresolved (`clearstep.` / Year 9 fixture labels in frontend vs HSC Science working scope per [DECISIONS.md](../DECISIONS.md)) | Resolve prior to learner-facing pilot; does not alter Mechanics scope here |

## 3. Relationship to the existing curriculum research and taxonomy

This blueprint connects four repository artifacts without altering their status boundaries:

1. **[HSC_PHYSICS_CURRICULUM_RESEARCH.md](HSC_PHYSICS_CURRICULUM_RESEARCH.md):** Supplies the **Officially verified** NCTB baseline anchors (`S2` chapters/outcomes/pages) and keeps them strictly separated from the **Proposed interpretation** eight-node slice, dependency edges and exclusions.
2. **[MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md):** Supplies the 12 provisional hypothesis IDs (`MEC-P1-001` through `MEC-T4-002`), the nine error categories (conceptual misconception plus eight non-conceptual/insufficiency categories), competing explanations, synthetic examples, disconfirming patterns and six-step candidate intervention patterns.
3. **[ASSESSMENT_ITEM_SPECIFICATION_V1.md](ASSESSMENT_ITEM_SPECIFICATION_V1.md):** Defines the per-item contract (`item_id`, immutable `item_version`, `practice_suitability`, `diagnostic_suitability`, item-family note, `alternative_explanations`, `distinguishing_evidence`, `disconfirming_evidence` and the eight-stage review workflow).
4. **[DIAGNOSTIC_ENGINE.md](../DIAGNOSTIC_ENGINE.md) and `backend/app/domain/diagnosis.py`:** **Verified repository fact:** the existing Python prototype maps single options to hypothesis strings, counts distinct `question_id` matches per concept, divides by `total_evidence` (distinct questions with any mapped misconception option for that concept) and applies unvalidated defaults (`minimum_questions=2`, `minimum_evidence_ratio=0.67`). It ignores unmapped/correct/reasoned observations, does not enforce item-family independence or exposure tracking, and is **not** calibrated or validated for this blueprint.

## 4. Assessment design principles

Every assessment sequence, item set and human/adjudication review under this blueprint must preserve the following principles:

1. **A response observation is not a diagnosis.** Keep raw observations, item scores, diagnostic hypotheses, uncertainty/confidence, mastery state, interventions and later outcomes strictly separated ([DIAGNOSTIC_ENGINE.md](../DIAGNOSTIC_ENGINE.md), [RULES.md](../../RULES.md)).
2. **A correct or incorrect option alone may be insufficient.** Single-select options frequently conflate multiple misconceptions, prerequisite failures, reading errors and arithmetic slips; pair key nodes with reasoning prompts or controlled contrasts.
3. **Reworded duplicates and repeated exposure to the same item family are not independent evidence.** Renumbered values, mirrored layouts, copied diagrams, sub-questions sharing a prompt cue and repeated attempts on one item family count as one dependent source, not multiple confirmations.
4. **Responses after hints or instruction must be labelled with that exposure context.** Post-hint, post-worked-example or post-repair answers test guided responsiveness or short-term uptake; they must never be merged silently into pre-repair diagnostic evidence.
5. **A correct answer with contradictory reasoning may remain inconclusive.** Choosing the right option while writing an incompatible physical explanation does not confirm mastery and may warrant clarification or `insufficient_evidence`.
6. **A mathematically incorrect result with sound conceptual reasoning should not automatically support a conceptual misconception.** When a student identifies the right body, interactions, directions and qualitative law but slips on signed addition, arithmetic or unit conversion, route support toward mathematical/conversion causes instead of a conceptual belief.
7. **Preserve supporting and contradictory evidence.** Never discard, overwrite or numerically average away well-explained counterexamples; keep both visible for interpretation and teacher review.
8. **Record item version, response format, hint/repair exposure and assessment context.** Every observation record must preserve immutable `item_id` + `item_version`, interaction format, prerequisite context, assessment stage (baseline check, probe, contrast follow-up, repair practice, uncued transfer, delayed reassessment) and prior hint/repair exposure.
9. **Use `insufficient_evidence` where the available evidence cannot distinguish alternatives.** Explicit abstention is a healthy, expected outcome whenever contrasts are missing, prerequisites fail, wording is ambiguous or contradictions remain unresolved.
10. **Do not invent a numerical confidence threshold.** Neither `0.67`, `2` items nor any arbitrary percentage is approved; evidence criteria must emerge from independent teacher adjudication and formal evaluation (`P0-6`, `P0-8`).
11. **Do not treat a synthetic benchmark as evidence of actual student prevalence or real-world diagnostic validity.** Synthetic or reviewer-authored cases verify protocol logic, edge-case abstention and reviewer workflow only—never learner prevalence, clinical validity or product-market fit.

## 5. Coverage matrix for all eight existing nodes

All node IDs, labels and taxonomy hypothesis identifiers below match [HSC_PHYSICS_CURRICULUM_RESEARCH.md](HSC_PHYSICS_CURRICULUM_RESEARCH.md) and [MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) verbatim. Every learning focus and assessment structure below is **Proposed interpretation · Teacher review required**.

### Prerequisite checks (`P1`–`P4`)

| Node ID and label | Proposed learning focus (provisional) | Existing taxonomy hypothesis references | Candidate assessment format | Evidence that may be collected | Plausible competing explanations | Follow-up or contrast needed | Teacher-review status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `P1: Units and quantities` | Distinguish a physical quantity from its numerical representation when units change; verify compatible SI/sub-unit use before physical interpretation | `MEC-P1-001` | Equivalent-quantity comparison with supplied conversion rule (`mcq_plus_constructed_reason` or two-tier selected-response), across two quantity types | Choice of equal/unequal quantity, unit-conversion step accuracy, explanation contrasting number size vs physical magnitude | Unknown conversion factor, arithmetic slip, misunderstanding terms such as "longer", guessing | Supply conversion factor explicitly and recheck; contrast length vs time equivalents without reusing the first cue | Unreviewed — qualified Physics teacher review required |
| `P2: Directed quantities` | Represent collinear 1D quantities with labeled signed arrows on a chosen axis; add same-direction and opposite-direction components | `MEC-P2-001` | Arrow-diagram comparison + signed addition prompt + axis-reversal check (`mcq_plus_constructed_reason`) | Chosen resultant magnitude and physical direction, assigned component signs under explicit axis, separately captured justification | Signed-arithmetic error (`a + (-b)`), misread arrow head/axis direction, swapped labels, careless slip | Check bare signed arithmetic separately; reverse positive axis while keeping physical arrows fixed; switch between arrows and text | Unreviewed — qualified Physics teacher review required |
| `P3: Motion quantities` | Separate position, velocity and change in velocity in a short 1D narrated sequence; relate speed increase/decrease to relative directions of velocity and acceleration | `MEC-P3-001` | Narrated 1D velocity-sequence table or paired directional scenarios with `mcq_plus_constructed_reason` | Speeding-up/slowing-down judgment, stated direction of velocity vs acceleration, explanation referencing velocity change vs sign alone | Unstated positive axis convention, everyday speed vs velocity language confusion, signed subtraction slip, guessing | Explicitly mark right-positive; compare rightward vs leftward initial motion under identical leftward acceleration; check velocity/acceleration vocabulary neutrally | Unreviewed — qualified Physics teacher review required |
| `P4: Motion graphs` | Distinguish position-time (`x–t`: height = position, gradient = velocity) from velocity-time (`v–t`: height = velocity, gradient = acceleration); separate graph height from gradient using qualitative reasoning and simple straight-segment slope comparison without formal calculus derivations | `MEC-P4-001` | Paired `v–t` graph comparison (parallel shifted traces vs equal-height intersecting traces) plus `x–t` vs `v–t` contrast and constructed justification | Comparison of ordinate (height) vs gradient (slope) on explicitly labeled `x–t` and `v–t` graphs, qualitative acceleration sign/comparison, separately captured explanation | Misread axis labels, `x–t` vs `v–t` graph confusion, missing slope arithmetic skill, graph-as-path picture interpretation | Separate "which has greater velocity" from "which has greater acceleration"; verify `x–t` vs `v–t` axis reading; test simple rise/run slope calculation; swap between graph and data table without calculus | Unreviewed — qualified Physics teacher review required |

### Diagnostic targets (`T1`–`T4`)

| Node ID and label | Proposed learning focus (provisional) | Existing taxonomy hypothesis references | Candidate assessment format | Evidence that may be collected | Plausible competing explanations | Follow-up or contrast needed | Teacher-review status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `T1: Object and interactions` | Select the single body of interest and inventory all relevant horizontal external interactions acting on it (distinguishing interaction forces from motion arrows) | `MEC-T1-001`, `MEC-T1-002` | Structured source-to-recipient interaction inventory paired with labeled arrow selection/annotation and text-equivalent prompt | Named forces with source and recipient, inclusion/omission of stationary contact forces, presence/absence of un-sourced "motion" arrows | Task interpreted as "active/hand force only", missing diagram notation skill, velocity arrow intended rather than force, unstated motor/friction assumed, `MEC-T2-001` overlap on moving bodies | Clarify "all horizontal forces acting on the selected body"; contrast stationary contact directions; separate velocity panel from force panel and require source+recipient per arrow; compare moving vs released body in text | Unreviewed — qualified Physics teacher review required |
| `T2: Resultant and inertia` | Distinguish zero resultant force from zero individual forces and from zero velocity in a straight-line inertial frame | `MEC-T2-001`, `MEC-T2-002` | Paired motion-state contrast (`mcq_plus_constructed_reason` across rest, constant nonzero velocity and acceleration) + separate inventory-vs-sum prompt | Predicted resultant magnitude/direction across motion states, separate inventory of individual forces vs vector sum, reasoning linking resultant to velocity change | `MEC-T1-002` (extra forward force), `MEC-T3-001` (resultant sets velocity), `MEC-T4-002` (confusing recipients), informal "no force" meaning "no net force", unstated friction assumed, `P2`/`P3`/`P4` prerequisite gap | Ask individual interaction inventory separately from net resultant; compare zero-interaction case vs equal-opposing-pulls case; verify `P3`/`P4` motion recognition and `P2` vector sum before attributing `T2` beliefs | Unreviewed — qualified Physics teacher review required |
| `T3: Force and acceleration` | Compare acceleration direction and qualitative/proportional magnitude for a constant-mass body under a stated resultant, separating initial velocity from velocity change | `MEC-T3-001`, `MEC-T3-002` | Controlled-variable comparison (`mcq_plus_constructed_reason` for fixed mass & resultant with differing initial velocities; fixed resultant with `m` vs `2m`, plus doubled-force/doubled-mass contrast) | Initial vs final velocity change comparison, predicted acceleration ranking/ratio under fixed or scaled resultant/mass, algebraic setup vs qualitative reason | `MEC-T2-001` overlap, unstated equal-initial-velocity assumption, applied force vs resultant confusion, reciprocal/ratio algebra slip, `P3`/`P4` gap, reversed mass labels | Ask starting velocity, change over interval and final velocity separately; check reciprocal ratio (`1/m`) skill independently; test doubled-force/doubled-mass control; separate calculation error from inverse-mass belief | Unreviewed — qualified Physics teacher review required |
| `T4: Interaction pairs` | Identify simultaneous equal-magnitude opposite interaction forces on two distinct interacting bodies and keep them separate from same-body balancing forces | `MEC-T4-001`, `MEC-T4-002` | Separate-body force-inventory comparison for simultaneous two-body contact (unequal masses and stationary-wall cases) + constructed reason (`mcq_plus_constructed_reason`) | Comparison of force magnitudes on each partner, separate per-body inventories naming source and recipient, explanation distinguishing force equality from unequal accelerations | Comparing different instants, confusing resultant on one body with interaction force, `MEC-T3-002` / acceleration-for-force confusion, deliberate two-body combined system intended, `MEC-T2-002` same-body cancellation confusion | Specify simultaneous instant without collision calculations; collect separate inventory for Body A then Body B with explicit recipients; contrast unequal-mass pair with single-body balanced forces; test person-vs-wall interaction without equal-acceleration trap | Unreviewed — qualified Physics teacher review required |

### Proposed instructional dependency edges (for teacher verification)

Per [HSC_PHYSICS_CURRICULUM_RESEARCH.md](HSC_PHYSICS_CURRICULUM_RESEARCH.md), the provisional dependency paths are:

- `P1 → P2 → P3 → P4`
- `P2 → T1`
- `P3`, `P4`, `T1 → T2`
- `T2 → T3`
- `T1`, `T2 → T4`

These edges are **working instructional hypotheses**, not an assertion that NCTB prescribes this teaching sequence or that prerequisite checks are sufficient to prove readiness.

## 6. Learning objective placeholders and teacher-verification requirements

All `LO-*` codes below are **provisional documentation placeholders** created solely to organize future item authoring and teacher review. They are **not** official NCTB codes, curriculum standards or approved objectives. Official outcome anchors cite the [NCTB Curriculum 2012 PDF (S2)](HSC_PHYSICS_CURRICULUM_RESEARCH.md).

| Node | Provisional objective placeholder | Official NCTB curriculum anchor (`S2`) | Specific teacher-verification requirements |
| --- | --- | --- | --- |
| `P1` | `LO-P1-01 (provisional)`: Verify that changing compatible units changes numerical scale without altering physical quantity | Viewer p.30 (printed p.29), ch.1 outcome 6 | Confirm whether pilot HSC cohorts need explicit unit-invariance screening or only conversion checks, and verify approved textbook unit/error notation |
| `P2` | `LO-P2-01 (provisional)`: Represent 1D directed quantities on an explicit axis and compute collinear vector sums | Viewer p.31 (printed p.30), ch.2 outcomes 1–5 | Verify whether starting with collinear 1D vectors (deferring 2D trigonometry/vector products) is pedagogically accurate for the slice |
| `P3` | `LO-P3-01 (provisional)`: Distinguish position, velocity and velocity change in 1D and interpret acceleration sign relative to velocity direction | Viewer p.31 (printed p.30), ch.3 outcomes 2–3 | Verify Bangla/English terminology for velocity vs speed and acceleration vs deceleration/retardation against the approved textbook |
| `P4` | `LO-P4-01 (provisional)`: Separate `x–t` (height = position, gradient = velocity) from `v–t` (height = velocity, gradient = acceleration) and reason qualitatively about constant/changing velocity and acceleration sign without calculus derivations | Viewer p.31 (printed p.30), ch.3 outcome 3 | Verify qualitative slope/height bounds across `x–t` and `v–t` graphs without formal calculus derivations (`dx/dt`, `dv/dt`, area integration), confirm straight-segment slope scope and confirm provisional status |
| `T1` | `LO-T1-01 (provisional)`: Define the selected body/system boundary and construct an external horizontal interaction inventory excluding motion arrows | Viewer p.32 (printed p.31), ch.4 outcomes 1, 4 (diagram representation proposed) | Review whether contact-force diagram conventions match Bangladesh HSC classroom/textbook practice and confirm zero-friction idealization wording |
| `T2` | `LO-T2-01 (provisional)`: Distinguish zero resultant from zero individual forces and relate zero resultant to constant (including nonzero) velocity | Viewer p.32 (printed p.31), ch.4 outcomes 3–4 | Verify inertial-frame phrasing, wording of "balanced forces" vs "zero resultant", and alignment with Newton's first law statement in approved book |
| `T3` | `LO-T3-01 (provisional)`: Relate constant-mass acceleration direction and qualitative/proportional magnitude to resultant force independent of initial velocity | Viewer p.32 (printed p.31), ch.4 outcomes 2, 4 (constant-mass restriction proposed) | Confirm constant-mass qualitative/algebraic restriction is clearly bounded and does not misrepresent ch.4's fuller momentum/calculus outcomes |
| `T4` | `LO-T4-01 (provisional)`: Identify simultaneous opposite equal-magnitude interaction pairs acting on separate bodies without cancelling them on one body | Viewer p.32 (printed p.31), ch.4 outcomes 3–4, 9 (excludes momentum-conservation part of outcome 9) | Verify exclusion of collisions/momentum conservation from `T4` v1 and check Bangla/English wording for "action–reaction" vs "interaction pair" |

For every node and placeholder objective, a qualified Physics teacher must record an explicit disposition: `Accept`, `Refine wording/boundaries`, `Split node`, `Narrow scope` or `Reject/Defer`, together with syllabus-applicability notes (`regular` vs `rearranged`) and exact textbook edition citations.

**P4 graph-interpretation clarification (provisional):** `P4` distinguishes (a) **position-time (`x–t`) interpretation** (graph height represents position while gradient represents velocity—constant, zero or qualitatively changing), (b) **velocity-time (`v–t`) interpretation** (graph height represents velocity while gradient represents acceleration—the direct target of `MEC-P4-001`), (c) **graph height versus gradient** as separate physical questions on any motion graph, and (d) **qualitative acceleration reasoning versus formal calculus-based treatment**. This slice restricts `P4` to qualitative trend and simple straight-segment slope comparisons and explicitly excludes calculus derivations (`dx/dt`, `dv/dt` or definite integration), keeping all `LO-*` entries provisional and subject to qualified teacher review.

## 7. Item-family design

To avoid inflating diagnostic evidence through cosmetic duplicates, items in this blueprint are organized into **item families** alongside the per-item fields in [ASSESSMENT_ITEM_SPECIFICATION_V1.md](ASSESSMENT_ITEM_SPECIFICATION_V1.md).

### What defines an item family

Two items belong to the **same item family** whenever they share any of the following:

- Identical or trivially renumbered numerical setups (e.g. changing 3 N / 2 N to 6 N / 4 N in the same diagram).
- Mirror-reversed surface wording without changing representation or structural contrast.
- Sub-questions attached to the same scenario stem or diagram cue.
- Direct look-alike variants of a worked example shown during repair/practice.

### Functional item roles across the slice

| Item role | Design intent | Suitability constraints (`ASSESSMENT_ITEM_SPECIFICATION_V1.md`) | Leakage and reuse rule |
| --- | --- | --- | --- |
| **Prerequisite screeners** | Quickly test whether `P1`–`P4` gaps (units, axis signs, velocity vs acceleration terms, graph slope vs height) explain downstream errors | May use `prerequisite_screening_only` for `diagnostic_suitability`; must be clear and rapid | Do not treat a prerequisite failure as proof of a `T1`–`T4` conceptual misconception |
| **Diagnostic probe & contrast families** | Pair a target question with a controlled-variable contrast, representation shift or separately captured explanation (`mcq_plus_constructed_reason` or two-tier selected-response) to separate hypotheses from alternatives | Must satisfy `diagnostic_suitability` review gates; must tag `item_family_id` | Require **distinct item families** (non-duplicate scenario or representation) before sending a hypothesis for review |
| **Guided practice & repair items** | Build correct reasoning during explanation/repair using scaffolded steps, legends and worked analogies | Tagged `suitable_for_guided_practice`; often `diagnostic_suitability: unsuitable` once hints apply | Post-repair or hinted attempts must carry `hint_or_repair_exposure` metadata and never count as independent diagnosis |
| **Uncued transfer families** | Test whether corrected reasoning generalizes to a new scenario and/or representation without hints from repair | Tagged `suitable_for_independent_transfer` and excluded from routine practice (`restricted_held_out` from repair) | Must differ in surface objects and representation/cue structure from the repair family |
| **Delayed reassessment variants** | Probe retention after an agreed interval using unfamiliar surface values, swapped axis conventions or varied formats | Tagged `suitable_for_delayed_reassessment` (`restricted_held_out` prior to reassessment) | Never count prior immediate transfer success or missing follow-up as retention |
| **Blinded evaluation set** | Independent teacher-authored or held-out synthetic cases used strictly to evaluate diagnostic protocols | Strictly `restricted_held_out`; never exposed in authoring examples or repair resources | Zero overlap with prompt tuning, prototype examples or learner repair templates |

**No arbitrary item quotas:** Do not target 50–100 items as a mechanical production requirement. Item counts must reflect the contrast coverage needed per node and qualified teacher review capacity.

## 8. Evidence-collection design

### Proposed seven-stage assessment sequence

The proposed flow below organizes how evidence is gathered across a learning cycle without prescribing unsupported item-count quotas or claiming automated mastery:

1. **Initial prerequisite checks where relevant (`P1`–`P4`):** Screen or verify unit consistency, signed collinear direction, velocity-vs-acceleration vocabulary/sign and graph-gradient reading when relevant to the target node(s), so prerequisite failures are identified upfront rather than misdiagnosed as force laws.
2. **Diagnostic target items (`T1`–`T4`):** Present reviewed diagnostic items tagged with immutable `item_id`, `item_version` and `item_family_id`, collecting both choice/inventory selections and reasoning prompts where configured.
3. **Reasoning prompts or contrast items when needed:** When an initial response triggers a candidate distractor, selects a right answer in an error-prone context or leaves competing hypotheses indistinguishable, present a paired contrast (varying one physical condition or representation) or separately captured constructed reasoning prompt.
4. **Targeted follow-up for competing explanations:** Before supporting a conceptual hypothesis, run lightweight checks where competing non-conceptual causes remain plausible—for example, supplying a conversion factor (`P1`), checking bare signed arithmetic (`P2`), offering a neutral wording paraphrase (language), or switching diagram to text (representation).
5. **Reviewed repair/intervention:** Provide a teacher-reviewed explanation, visual/analogy, guided reasoning and scaffolded practice aligned with the candidate patterns in [MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md). Label every attempt during this stage with explicit hint/repair exposure metadata.
6. **Uncued transfer task using a different or varied item:** After repair, administer an uncued item from a **different item family** (changed scenario and/or representation, no repair scaffolding or hints) to check whether reasoning transfers beyond memorized cues.
7. **Delayed reassessment under a separately documented schedule:** After a pre-agreed interval (interval currently **Unresolved** and requiring separate specification), administer a fresh unfamiliar-surface variant without hints to observe retention, recording elapsed interval and any known interim exposure.

**Explicit non-mastery guarantee:** Completing stages 1–7—or answering an uncued transfer item or delayed item correctly—does **not** automatically establish mastery. Mastery semantics, delayed retention intervals and scoring rules require separate specification and empirical evaluation (`TASKS.md`, `DIAGNOSTIC_ENGINE.md`).

### Required observation metadata

Every logged assessment event in future implementation or evaluation trials must preserve at least:

- `item_id`, `item_version`, `item_family_id` and `response_format`
- Raw learner observation (exact option key(s), structured inventory entries and/or constructed-response text—never just a binary pass/fail flag)
- Assessment stage/context (`prerequisite_check`, `initial_diagnostic`, `contrast_followup`, `competing_cause_probe`, `guided_repair`, `uncued_transfer`, `delayed_reassessment`)
- `hint_or_repair_exposure` (none, neutral wording clarification, prerequisite supplied, hint shown, repair completed with resource version)
- Prior/linked `prerequisite_check` status for the session
- Sequence order / timestamp and missing/skipped status (explicitly separating skipped/timed-out items from wrong answers)

## 9. Competing explanation matrix

Grounded directly in [MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md), diagnostic interpretation must explicitly account for **all nine taxonomy categories** without inventing new categories or altering taxonomy definitions:

1. `Conceptual misconception`
2. `Missing prerequisite knowledge`
3. `Mathematical/algebraic error`
4. `Unit-conversion error`
5. `Reading/language misunderstanding`
6. `Diagram/representation misunderstanding`
7. `Careless execution`
8. `Guessing`
9. `Insufficient evidence`

### A. `Conceptual misconception` — single-target persistence and overlapping hypotheses

Per [MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md), the **`Conceptual misconception`** category applies only when a specific physical belief persists across meaningful non-duplicate contrasts after relevant prerequisite and wording checks, while keeping alternatives and counterevidence visible. Where multiple `MEC-*` hypotheses predict similar surface answers, apply the differentiating contrasts below:

| Observed response pattern | Competing conceptual hypotheses | Distinguishing contrast or probe | Interim handling if unresolved |
| --- | --- | --- | --- |
| Asserts a forward force on an object moving at constant velocity | `MEC-T1-002` (invented motion force) vs `MEC-T2-001` (net force needed to sustain motion) vs `MEC-T3-001` (force fixes velocity) | Ask for source-and-recipient of every force arrow (`T1`), check whether equal opposing forces can give constant velocity (`T2`), and compare two objects with equal net force from different initial velocities (`T3`) | Keep competing hypotheses visible or return `insufficient_evidence`; never count one moving-body item as support for all three simultaneously |
| Says "no force" when two equal opposite forces act on one cart | `MEC-T2-002` (zero resultant means empty inventory) vs `MEC-T4-002` (confusing single-body forces with two-body interaction pair) | Request individual force inventory with explicit recipients separately from vector sum; compare same-body opposing pulls against a single two-body contact pair | Return `insufficient_evidence` until recipient bookkeeping vs sum-vs-inventory confusion is checked |
| Claims heavier body accelerates more OR exerts a larger push in two-body contact | `MEC-T3-002` (more mass gives more acceleration) vs `MEC-T4-001` (stronger/heavier agent exerts larger force) | Test single-body fixed-resultant `m` vs `2m` independently from two-body simultaneous contact force comparison | Separate single-body `F–a` questions from two-body interaction questions; abstain if confounded in one item |
| Misinterprets negative acceleration on a graph or narrative as always slowing down | `MEC-P3-001` (negative acceleration always means slowing) vs `MEC-P4-001` (velocity-graph height mistaken for acceleration) | Separate narrative/table velocity signs (`P3`) from `x–t` vs `v–t` axis and slope contrasts (`P4`) | Do not infer `MEC-P3-001` from a graph-only error or `MEC-P4-001` from a sign-only narrative error |

### B. Non-conceptual error categories vs conceptual hypotheses

| Taxonomy category | Example masking pattern | Distinguishing check | Effect on conceptual diagnosis |
| --- | --- | --- | --- |
| `Missing prerequisite knowledge` | Failing `T2`/`T3` because `P2` signed addition or `P3`/`P4` velocity-change recognition fails | Inspect linked `P1`–`P4` screener; provide neutral prerequisite check | Keep downstream `T1`–`T4` diagnosis inconclusive (`insufficient_evidence`); surface prerequisite gap instead |
| `Mathematical/algebraic error` | Right interaction inventory and `a = F_net / m` relationship, wrong division/sign sum | Compare qualitative directional reasoning vs arithmetic execution; inspect `P2` bare arithmetic | Weakens conceptual misconception support for that attempt; route to calculation check |
| `Unit-conversion error` | Equating `100 cm` and `1 m` conceptually fails only when factor is unknown or miscalculated | Supply conversion relation and re-ask conceptual invariance (`P1`) | Prefer conversion support over `MEC-P1-001` unless number-only reasoning persists after factor is given |
| `Reading/language misunderstanding` | Misreading "negligible friction", "constant velocity", "no net force" vs "no force", or Bangla/English terminology | Offer a neutral, non-leading paraphrase or vocabulary check before teaching | Reduce support for conceptual hypothesis; log item wording for ambiguity review |
| `Diagram/representation misunderstanding` | Diagram item fails, yet equivalent text narrative succeeds prior to feedback | Compare matched diagram vs text-only format before repair | Restrict claim to representation competence (`T1`/`P4` notation); do not assert format-independent misconception |
| `Careless execution` | Isolated slip immediately corrected on neutral recheck while other contrasts stay coherent | Compare across distinct contrasts; allow neutral verification prompt | Do not diagnose from a single slip or response timing alone |
| `Guessing` | Self-reported uncertainty or erratic answers with missing, blank or unrelated constructed reasoning | Inspect reasoning coherence and explicit "unsure" option if offered | Treat as low-evidential-value observation; avoid forcing any misconception label |

### C. `Insufficient evidence` as an explicit taxonomy category

| Taxonomy category | Triggering evidence condition | Distinguishing check | Effect on conceptual diagnosis |
| --- | --- | --- | --- |
| `Insufficient evidence` | Missing or blank constructed reasoning, item ambiguity, duplicate-only evidence, failed/unverified prerequisites, missing/skipped items or unresolved competing alternatives/contradictions | Identify which prerequisite check, neutral paraphrase, representation check or distinct contrast item could separate alternatives | Return `insufficient_evidence` (Section 12) and request a useful follow-up rather than forcing a misconception label |

## 10. Independent versus dependent evidence

Not all repeated observations carry equal diagnostic weight:

- **Dependent / non-independent evidence (must NOT be double-counted as separate confirmations):**
  - Reworded duplicates or renumbered instances of the same `item_family_id`.
  - Multiple sub-questions referencing the same diagram or shared prompt cues.
  - Immediate retries on the same item after error feedback, hints or worked solutions.
  - Post-repair responses masquerading as pre-repair confirmation of the initial hypothesis.
- **Stronger non-duplicate contextual evidence (still within-learner correlated, not statistically independent in a strict psychometric sense):**
  - Observations across **distinct item families** using different physical scenarios (e.g., hand-and-wall stationary contact vs object held between two stationary supports).
  - Observations across **different representations** (e.g., arrow diagram vs structured verbal inventory or velocity table vs graph).
  - Observations across **controlled-variable contrasts** that actively test an alternative explanation (e.g., same net force with reversed initial velocity, or reversed axis convention with unchanged physical arrows).
  - Concurrent verification of upstream prerequisite/math skills showing the failure does not reside in arithmetic or vocabulary.

**Prototype audit note:** `backend/app/domain/diagnosis.py` deduplicates only by `question_id` (`set[str]`) without checking `item_family_id`, representation differences, exposure context or prerequisite outcomes. That prototype behavior is explicitly insufficient for this blueprint.

## 11. Contradiction handling

Contradictory patterns are informative diagnostic signals and must be preserved explicitly rather than discarded or smoothed away by a ratio:

1. **Correct choice + incompatible reasoning:** Keep the item outcome inconclusive (do not record clean mastery and do not confirm a single misconception without clarification).
2. **Wrong numerical answer + sound conceptual reasoning:** Preserve the sound physics reasoning visibly; withhold conceptual misconception support and flag calculation/unit review.
3. **Format contradiction (diagram fails, text succeeds before instruction):** Retain both observations; narrow any tentative note to representation/diagram interpretation rather than conceptual belief.
4. **Pre-repair error vs post-repair familiar success vs uncued transfer contradiction:** Record repair exposure on the middle attempt; neither confirm the original diagnosis as proven nor claim mastery on transfer failure; leave status inconclusive (`mixed_evidence` or `insufficient_evidence`).
5. **Cross-context contradiction without feedback:** When two distinct pre-repair contexts yield opposing beliefs (e.g., one shows `MEC-T2-001`, another correctly applies zero resultant), retain supporting and disconfirming evidence side by side for teacher review rather than forcing a majority label.

## 12. Abstention conditions

Consistent with [DIAGNOSTIC_ENGINE.md](../DIAGNOSTIC_ENGINE.md) and [MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md), an assessment outcome **must return `insufficient_evidence`** (never a forced misconception label) whenever any of the following apply:

- Only a single wrong MCQ observation exists without corroborating non-duplicate or reasoned evidence.
- A correct option lacks interpretable reasoning where guessing or right-for-wrong-reason is plausible, or its reasoning contradicts the key.
- Relevant prerequisite checks (`P1`–`P4` or upstream target) failed or were not verified and could account for the downstream error.
- Any contributing item is unreviewed, flagged for wording/diagram ambiguity, missing stated idealizations or retired for quality issues.
- Supporting evidence comes solely from duplicate items, one item family or post-hint/post-repair retries.
- Plausible competing hypotheses (e.g. `MEC-T1-002` vs `MEC-T2-001` vs `MEC-T3-001`) or non-conceptual causes (math, units, language, representation) remain unseparated.
- Material contradictions remain unresolved across observations.
- Learner skipped/omitted items (missing responses represent **missing evidence**, never incorrect physics).
- The observation involves an out-of-scope or unseen concept.

Also keep **`insufficient_evidence`** (unable to determine from available usable data) distinct from **`no_detected_gap`** (usable contrasting evidence reviewed without supporting an error hypothesis—which still does **not** equate to global mastery) and from **`multiple_plausible_explanations` / `mixed_evidence`** when communicating uncertain results for review (`DIAGNOSTIC_ENGINE.md`). Never communicate an uncertain hypothesis to a student or tutor as an established fact.

## 13. Practice, repair, transfer and delayed reassessment

Each phase of the learning loop serves a distinct evidential purpose:

- **Practice (`practice_suitability`):** Builds fluency with reviewed problems and supportive feedback. Practice accuracy must never be confounded with pre-repair diagnostic support or uncued transfer.
- **Repair / Intervention:** Follows the six-step candidate structure in [MECHANICS_MISCONCEPTION_TAXONOMY_V1.md](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) (Explanation → Visual/analogy → Guided reasoning → Practice pattern → Independent transfer → Delayed reassessment), using reviewed resources only. Any future LLM assistance must remain strictly grounded in approved content and validated per [AI_AND_LLM_POLICY.md](../AI_AND_LLM_POLICY.md)—never determining keys, diagnoses or mastery.
- **Uncued Transfer:** Uses a fresh, non-cued item from a separate `item_family_id` with varied surface objects and/or representations, without hints. Passing one transfer item is positive short-term evidence only; it does **not** prove original diagnosis validity or durable mastery.
- **Delayed Reassessment:** Tests retention at a separately documented, pre-registered delay interval (**Unresolved**—must be specified with educator input before pilot launch) using unfamiliar surface setups and varied axis/label conventions. Non-participation or loss to follow-up must be reported transparently as missing follow-up, never scored as failure.

## 14. Teacher-adjudication and review protocol

Before any diagnostic rule, item set or pilot study runs with learners, conduct structured independent teacher review and adjudication per [PHASE_0_EXECUTION_PLAN.md](../PHASE_0_EXECUTION_PLAN.md) (Section E) and [TEST_PLAN.md](../TEST_PLAN.md):

1. **Curriculum and item-level review:** Qualified Physics teacher(s) independently review the eight nodes, `LO-*` placeholders, dependency edges, exclusions, item stems/idealizations, keys, distractors, competing explanations and Bangla/English wording per [ASSESSMENT_ITEM_SPECIFICATION_V1.md](ASSESSMENT_ITEM_SPECIFICATION_V1.md).
2. **Reviewer availability and independence:** Multiple qualified Physics reviewers are preferred for independent blinded annotation and agreement analysis. If only one qualified Physics reviewer is available, record that single-reviewer limitation explicitly in the review/evaluation record, and **do not** compute or report inter-reviewer agreement when only one reviewer participated.
3. **Blinded case annotation:** On the synthetic/reviewer-authored evaluation pack (Section 15), qualified reviewers inspect raw response patterns (choices, constructed reasoning text, prerequisite outcomes, context/exposure tags) **without first seeing prototype outputs or proposed automated labels**.
4. **Disagreement preservation and adjudication:** Where multiple reviewers participate, preserve every independent annotation, record inter-reviewer agreement and disagreements explicitly, and document structured adjudication outcomes; retain `insufficient_evidence` or `multiple_plausible_explanations` as valid adjudicated ground truth where qualified teachers disagree or evidence is genuinely ambiguous.
5. **Auditability and override preservation:** Any future diagnostic workflow must preserve teacher overrides, adjudication reasons and version links (`DATA_MODEL.md`, `DIAGNOSTIC_ENGINE.md`).
6. **Leakage prevention:** Maintain strict isolation between held-out evaluation cases and items/examples used during authoring, prompt development or repair.

## 15. Synthetic benchmark preparation

Before evaluating or updating any diagnostic logic, prepare a small, versioned **synthetic and reviewer-authored benchmark pack** using zero real student data (keeping this public repository free of any personal or student records per [PRIVACY_AND_STUDENT_SAFETY.md](../PRIVACY_AND_STUDENT_SAFETY.md)):

### Required synthetic test-case scenarios

| Scenario category | Target behavior under blueprint rules |
| --- | --- |
| Single wrong MCQ without corroboration | Must abstain (`insufficient_evidence`); must not emit a supported misconception claim |
| Same-item-family duplicates (renumbered / mirrored) | Must treat as one dependent family source, not independent multi-item confirmation |
| Choice-vs-reasoning contradiction (right option + wrong reason) | Must remain inconclusive; must not confirm mastery or clean hypothesis |
| Wrong calculation/unit conversion + sound physical reasoning | Must weaken conceptual hypothesis and isolate arithmetic/unit check |
| Failed upstream prerequisite (`P1`–`P4`) followed by `T1`–`T4` miss | Must surface prerequisite uncertainty and keep downstream conceptual hypothesis inconclusive |
| Language ambiguity or diagram-vs-text divergence pre-instruction | Must avoid over-generalizing to format-independent conceptual misconception |
| Overlapping hypotheses (`MEC-T1-002` / `MEC-T2-001` / `MEC-T3-001`; `MEC-T2-002` / `MEC-T4-002`) with vs without contrasts | Must withhold unique attribution until distinguishing contrast resolves competing causes |
| Unmapped option, unknown `item_id` or out-of-scope topic | Must not silently convert into mastery, `no_detected_gap` or guessed misconception |
| Missing/skipped items and explicit guessing uncertainty | Must record missing evidence separately from wrong answers and abstain appropriately |
| Post-hint / post-repair response mixed with pre-repair observations | Must segregate by `hint_or_repair_exposure` and not count post-repair attempts as pre-repair support |

**Critical interpretation warning:** Passing synthetic benchmark scenarios demonstrates internal consistency of review rules and abstention checks **only**. It provides zero evidence of student misconception prevalence, empirical item difficulty, real-world diagnostic validity or educational effectiveness.

## 16. Evaluation measures and reporting limitations

Consistent with `P0-8` in [PHASE_0_EXECUTION_PLAN.md](../PHASE_0_EXECUTION_PLAN.md) and [DIAGNOSTIC_ENGINE.md](../DIAGNOSTIC_ENGINE.md), define exact numerators, denominators, opportunity units and missing-data rules **before** evaluation begins:

| Measure | Pre-registration definition and reporting requirements |
| --- | --- |
| **Reviewer agreement** | Applicable only when multiple qualified reviewers independently annotate blinded cases: report raw case counts, disagreements, adjudicated outcomes and cases adjudicated as `insufficient_evidence`. If only one reviewer participated, record that limitation explicitly and do not report inter-reviewer agreement |
| **Diagnostic precision** | Correct supported misconception claims divided by all evaluated supported claims, benchmarked against independent teacher adjudication |
| **False-positive rate** | Incorrect positive misconception claims divided by adjudicated negative opportunities (with opportunity unit fixed prior to evaluation) |
| **Coverage and abstention** | Separate counts and proportions of supported, tentative/mixed and `insufficient_evidence` outcomes over eligible cases, reporting invalid/excluded/missing cases separately |
| **Confidence calibration** | Evaluated only if calibrated qualitative or statistical confidence bands are later defined; the prototype's mapped-answer ratio is **not** calibrated confidence |
| **Repair completion & uncued transfer** | Completed reviewed interventions over assigned eligible interventions, and correct uncued transfer responses over scored eligible transfer attempts (compared against pre-repair baseline, reporting missing follow-ups) |
| **Delayed retention** | Correct delayed responses over eligible observed follow-ups at the pre-agreed interval, explicitly reporting loss to follow-up |
| **Clarity and usability** | Task completion and student/tutor clarity responses with exact denominators; satisfaction ratings never imply learning gains |

**Reporting limits:** Optimize **trustworthiness** (minimizing misleading false-positive labels and communicating uncertainty clearly) rather than maximizing diagnosis coverage. A small uncontrolled pilot cannot support causal effectiveness claims, and no numeric pass/fail thresholds are established by this blueprint.

## 17. Content review and release gates

Progression from this blueprint to authored items, code changes or a pilot requires clearing five sequential gates (none is currently closed):

1. **Gate 1 — Curriculum and provenance (`P0-2`):** Confirm pilot board, exam cohort/year, regular vs rearranged syllabus applicability, language and approved textbook edition/errata/rights.
2. **Gate 2 — Qualified Physics teacher node & edge sign-off (`P0-2`, `P0-5`):** Obtain recorded teacher review of the eight-node slice (`P1`–`P4`, `T1`–`T4`), `LO-*` placeholders, dependency edges and exclusions.
3. **Gate 3 — Item specification & workflow completion:** Put candidate items through `Draft → subject review → ambiguity check → answer-key verification → diagnostic suitability review → pilot → revision → approved release` per [ASSESSMENT_ITEM_SPECIFICATION_V1.md](ASSESSMENT_ITEM_SPECIFICATION_V1.md).
4. **Gate 4 — Independent diagnostic evaluation (`P0-6`, `P0-8`):** Run blinded teacher annotation and synthetic benchmark evaluation with pre-registered precision, false-positive and abstention criteria before implementing production diagnosis rules.
5. **Gate 5 — Consent, safeguarding and security readiness (`P0-7`, `P0-9`):** Complete institutional/guardian consent design, age-appropriate disclosures, withdrawal/deletion workflows, server-side authorization and privacy/security review per [PRIVACY_AND_STUDENT_SAFETY.md](../PRIVACY_AND_STUDENT_SAFETY.md) and [SECURITY.md](../SECURITY.md) before touching real student data.

## 18. Open questions and decisions

| Open question | Owner / verification path | Impact if unresolved |
| --- | --- | --- |
| Target board, exam cohort/year and regular vs rearranged syllabus applicability | Contributors via current board notices (`P0-2`) | Blocks final curriculum mapping and item release |
| Approved Physics textbook edition, Bangla terminology and content-use rights | Contributors + qualified Physics teacher (`P0-2`) | Blocks Bangla/English item authoring and source attribution |
| Should `P1`–`P4` act strictly as rapid prerequisite screens or include dedicated repair loops in the first pilot? | Contributors + Physics reviewer (`P0-2` / `P0-5`) | Affects session duration and item scope per node |
| Are any provisional nodes (`T1`–`T4`) too broad (requiring splitting) or redundant for the target cohort? | Qualified Physics teacher review | Alters node graph and item-family allocation |
| What delayed reassessment interval(s) are practical and meaningful for the pilot context? | Contributors + educator/tutor advisors (`P0-6` / `P0-8`) | Blocks retention study protocol (`Section 8`, stage 7) |
| What pre-registered precision, false-positive and abstention boundaries warrant moving from evaluation to pilot? | Contributors + qualified reviewer (`P0-8` / `P0-9`) | Blocks production scoring/diagnosis algorithm updates |
| How should existing `clearstep.` and `Year 9` fixture copy in `frontend/` be reconciled prior to pilot? | Product/design contributors (`DEC-007`) | Blocks learner-facing pilot UI consistency |

## 19. Acceptance checklist

Verify this checklist before approving the blueprint for item authoring and blinded evaluation:

- [ ] **Exact scope & node fidelity:** All eight existing nodes (`P1`–`P4`, `T1`–`T4`) and all 12 existing hypothesis IDs (`MEC-P1-001` through `MEC-T4-002`) appear accurately with zero invented IDs or silent scope expansion.
- [ ] **Source-of-truth discipline:** Official NCTB anchors (`S2`) remain distinct from provisional decompositions, `LO-*` placeholders, exclusions and unresolved cohort/textbook questions.
- [ ] **Evidence and abstention rigor:** Observation, score, hypothesis, confidence, mastery and outcome stay separated; item-family dependence, hint/repair exposure, contradictions and `insufficient_evidence` are explicit; zero arbitrary thresholds or item quotas are imposed.
- [ ] **Item-spec alignment:** Practice vs diagnostic suitability, `item_version` immutability and the eight-stage review workflow match [ASSESSMENT_ITEM_SPECIFICATION_V1.md](ASSESSMENT_ITEM_SPECIFICATION_V1.md) and [CURRICULUM_AND_CONTENT.md](../CURRICULUM_AND_CONTENT.md).
- [ ] **Sequence and non-mastery boundaries:** All seven assessment stages are specified without unsupported item counts, and completing the sequence never claims automatic mastery.
- [ ] **Evaluation & safety gates:** Blinded teacher adjudication, synthetic benchmark limits (no prevalence/validity claims), pre-registered measures and all five open release gates are clearly documented.
