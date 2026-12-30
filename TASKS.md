# Project Task Board

Status: [ ] not started · [/] in progress · [x] complete · [?] blocked.

## Phase 0 — Desk research and feasibility

All research gates remain open. See [execution plan](docs/PHASE_0_EXECUTION_PLAN.md) for evidence labels, dependencies and acceptance criteria. Interviews are optional follow-up, not prerequisites.

- [/] P0-1: [Project source register](docs/research/SOURCE_REGISTER.md) drafted 29 Dec 2026. Citation limits and proposed roles recorded; named owners, review dates and source follow-up remain open.
- [/] P0-2: [Official-source curriculum baseline](docs/research/HSC_PHYSICS_CURRICULUM_RESEARCH.md) and [cohort-separated verification v1](docs/research/HSC_CURRICULUM_VERIFICATION_V1.md) drafted 29 Dec 2026. HSC 2027 and 2028 remain separate candidates. Still required: confirm board/year/candidate status and applicable amendments; verify approved textbook edition/rights; obtain qualified Physics teacher review of the eight-node proposal and exclusions. Do not mark complete before these evidence/review gaps close.
- [/] P0-3: [Competitor and substitute analysis v1](docs/research/COMPETITOR_AND_SUBSTITUTE_ANALYSIS_V1.md) documents ten public alternatives and distinguishes vendor claims, verified page facts, unknown features and access limits. Still required: validate current local Physics details, feature semantics, price/access and the unproven differentiation hypothesis; do not infer absent features.
- [/] P0-4: [Learning-problem evidence v1](docs/research/HSC_PHYSICS_LEARNING_PROBLEM_EVIDENCE_V1.md) reviews Bangladesh-related and international sources, limitations, transferability and U1-U4 follow-up. No Bangladesh HSC-specific learner study was verified; U3 remains unresolved, U4 is partial, and taxonomy/student/teacher validation remain open.
- [/] P0-5: Curriculum-node mapping and [provisional Mechanics taxonomy v1](docs/research/MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) drafted: 12 candidates across P1–P4/T1–T4, with synthetic examples, competing causes, distinguishing/disconfirming evidence and candidate interventions. Still required: qualified Physics teacher review, curriculum/textbook applicability checks and recorded reviewer dispositions; no student-validation or prevalence claim.
- [/] P0-6: Conceptual evidence/abstention proposal drafted in the taxonomy and diagnostic specification, including duplicate evidence, contradictions and prototype-confidence limitations. Still required: reviewed item/reasoning rubrics, independent teacher-adjudicated evaluation pack, measured false positives/agreement and approved evidence thresholds. No diagnostic implementation or evaluation is complete.
- [/] P0-7: Drafted [pilot readiness and student safety](docs/research/PILOT_READINESS_AND_STUDENT_SAFETY_V1.md), [consent and withdrawal](docs/research/PILOT_CONSENT_AND_WITHDRAWAL_DRAFT_V1.md), [data minimization and retention](docs/research/PILOT_DATA_MINIMIZATION_AND_RETENTION_V1.md) and a [go/no-go checklist](docs/research/PILOT_GO_NO_GO_CHECKLIST_V1.md). Still required: accountable owners, qualified reviews, cohort and supervised access selection, applicable permissions, safeguarding, retention/deletion rules and independent diagnostic evaluation. Live pilot: `PAUSE`. No recruitment, student contact or real student-data collection is authorized.
- [/] P0-8: Drafted the [diagnostic evaluation protocol](docs/research/DIAGNOSTIC_EVALUATION_PROTOCOL_V1.md), [metrics and denominators](docs/research/DIAGNOSTIC_METRICS_V1.md), [safety and abstention guidance](docs/research/DIAGNOSTIC_SAFETY_AND_ABSTENTION_V1.md) and [learning-effectiveness evaluation](docs/research/LEARNING_EFFECTIVENESS_EVALUATION_V1.md). Still required: name an evaluation owner and independent Physics reviewers, verify item versions and synthetic references, and agree on scope, comparator, sample coverage, windows, missing-data rules, uncertainty and success/stop criteria. Numerical targets are provisional and unapproved. Live pilot: `PAUSE`.
- [ ] P0-9: Review the evidence pack with a qualified Physics teacher and project contributors; record go/narrow/pause, unresolved risks and permissions for the next bounded task. Do not mark public-source hypotheses directly validated.

## Phase 1 — Content and diagnosis

- [ ] Teacher-review concept map, objectives and prerequisite edges.
- [ ] Define misconception taxonomy and evidence requirements.
- [ ] Specify and review diagnostic items, answer keys and distractors.
- [ ] Prepare a small reviewed set (planning range 50–100 items; validate).
- [ ] Define confidence, scoring, mastery and delayed reassessment semantics.
- [ ] Evaluate hypotheses against independent teacher annotations.
- [/] Draft [assessment item specification v1](docs/research/ASSESSMENT_ITEM_SPECIFICATION_V1.md) defining versioned item fields, practice-versus-diagnostic suitability, competing causes, disconfirming evidence and review gates. Still required: qualified teacher review, curriculum/textbook verification and item-level authoring/approval.
- [/] Draft [provisional Mechanics assessment blueprint v1](docs/research/MECHANICS_ASSESSMENT_BLUEPRINT_V1.md) defining the eight-node P1–P4/T1–T4 coverage matrix, objective placeholders, item-family rules, abstention/contradiction handling and adjudication protocol. Still required: qualified Physics teacher review, synthetic benchmark authoring, blinded teacher adjudication and evaluation gates.
- [ ] Prepare and teacher-adjudicate a blinded synthetic evaluation pack across P1–P4/T1–T4 before any scoring or diagnostic algorithm updates.
- [/] Draft [synthetic diagnostic benchmark v1](docs/research/SYNTHETIC_DIAGNOSTIC_BENCHMARK_V1.md) specifying 12 pre-implementation diagnostic safeguard cases (`SDB-MEC-01`–`SDB-MEC-12`), baseline-versus-post-intervention isolation, abstention rules and expected Python test assertions. Still required: qualified Physics teacher review, placeholder item verification and blinded teacher adjudication.

## Phase 2 — Foundations

- [ ] Approve MVP requirements, architecture and data model.
- [ ] Define roles, authorization matrix, consent and retention.
- [ ] Establish frontend/backend foundations, migrations and CI.
- [ ] Prepare synthetic seed data and local development workflow.

## Phase 3 — Student vertical slice

- [ ] Onboarding/consent and diagnostic session.
- [ ] Evidence capture and explainable gap report.
- [ ] Targeted intervention and independent verification.
- [ ] Delayed reassessment and progress history.
- [ ] Accessibility and responsive QA.

## Phase 4 — Tutor vertical slice

- [ ] Tutor/batch membership and access control.
- [ ] Privacy-safe batch aggregation.
- [ ] Remediation assignment and progress review.

## Phase 5 — Pilot

- [ ] Recruit pilot cohort (initial planning assumption: 30–50 students, 3–5 tutors).
- [ ] Complete privacy, consent, safeguarding and security review.
- [ ] Run pilot; assess diagnostic validity, learning outcomes and usability.
- [ ] Validate willingness to pay, retention and operating costs.
- [ ] Decide to expand, narrow, pivot or stop.

## Existing prototype baseline

- [x] Pure-Python mapped-answer diagnosis proof of concept and three unit tests are tracked in main; thresholds and misconception mappings are not teacher-validated.
- [x] Fixture frontend is merged into main; it is not integrated with the Python prototype.
- [/] Pure-Python domain foundations: curriculum, item, shared error handling and the 12-entry provisional Mechanics misconception catalogue have unit tests. PR #13 integrated item catalogue checks; `Q-Z2` lifecycle sign-off and qualified Physics teacher review remain open.
- [/] [Diagnostic evidence v1](docs/BACKEND_CONTRACTS_V1.md#63-response-raw-observation): complete raw records for synthetic `SDB-MEC-01` and `SDB-MEC-02`; partial coverage for `SDB-MEC-03` and `SDB-MEC-05` (four displayed selections without verified per-version option keys). Remaining fixtures, interpretation rules, blinded teacher adjudication and diagnostic evaluation are still open.
- [x] Validate raw provenance and distinct option keys against a caller-supplied immutable item version. This structural check does not complete benchmark mappings, teacher review or diagnostic validation.
- [x] Validate assessment references against identified raw evidence and a pinned item version. Identity resolution, ownership and assessment judgments remain outside this check.
- [x] Represent [explicit diagnostic assessments v1](docs/BACKEND_CONTRACTS_V1.md#64-score-separate-from-observation) in memory. Selection and reasoning judgments are supplied separately; source policy, teacher adjudication, persistence and diagnostic inference remain open.
- [x] Implement [immutable interpretation contracts v1](docs/BACKEND_CONTRACTS_V1.md#7-diagnostic-result-contract) in memory. Manual examples only; diagnostic rules, teacher adjudication, confidence and mastery semantics, blinded evaluation, remaining fixtures and authoritative option mappings stay open.
- [/] Local test runtimes: backend pytest suite ran in the project venv on 29 Dec 2026; frontend runtime and suite not rechecked in this checkpoint.

## Fixture interface

- [x] Student screens for the approved exports, including Activity history, Resources, and Help. Local example copy only.
- [ ] Tutor teaching resources, tutor help, and the other destinations that still have no approved export.

## Definition of done

Acceptance criteria met; relevant tests run; security/privacy reviewed; docs updated; changes reviewed and committed. Start with discovery; do not build broad functionality before curriculum review, source-backed problem/feasibility assessment and pilot access/consent readiness gates are reviewed. Secondary research alone does not establish direct user validation.
