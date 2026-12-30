# Repository handoff

Historical repository snapshot: 18 Nov 2026. Research updates below are dated 29 Dec 2026; older implementation and test notes remain historical unless explicitly rechecked. Evidence labels follow the [Phase 0 plan](docs/PHASE_0_EXECUTION_PLAN.md).

## P0-8 diagnostic and learning evaluation draft checkpoint — 30 Dec 2026

**Verified repository fact:** On branch `docs/p0-8-diagnostic-evaluation-protocol`, based on `main` at `98d697d`, this documentation-only draft adds four provisional research documents:

- [Diagnostic evaluation protocol](docs/research/DIAGNOSTIC_EVALUATION_PROTOCOL_V1.md) documents a synthetic, blinded independent-review design, comparators, versioning, leakage prevention, adjudication and proposed numeric discussion targets.
- [Diagnostic metrics](docs/research/DIAGNOSTIC_METRICS_V1.md) specifies target-level opportunity classes, case/claim counts, formulas and denominators, abstention and output coverage, reviewer agreement, missingness and fictional reconciled counts.
- [Diagnostic safety and abstention](docs/research/DIAGNOSTIC_SAFETY_AND_ABSTENTION_V1.md) covers unsupported attribution, alternative explanations, missing/versioned evidence, exposure, cautious communication and immediate pause proposals.
- [Learning-effectiveness evaluation](docs/research/LEARNING_EFFECTIVENESS_EVALUATION_V1.md) separately proposes pre-teaching learning measures, uncued transfer, unresolved delayed timing, comparator considerations and missing-follow-up reporting; its worked comparison is fictional.

**Open question:** Contributors must name an evaluation owner and qualified Physics reviewers, then agree on scope, item mappings, independent synthetic adjudication, sample coverage, uncertainty, comparator, timing and success/stop criteria before scoring. P0-8 remains in progress. No evaluation, learning outcome, threshold approval, student activity or P0-9 decision is claimed. The live pilot remains **`PAUSE`**.

## P0-7 pilot-readiness draft checkpoint — 30 Dec 2026

**Verified repository fact:** Based on `main` at `9c0fa7e`, this documentation-only checkpoint adds four provisional drafts:

- [Pilot readiness and student safety](docs/research/PILOT_READINESS_AND_STUDENT_SAFETY_V1.md) compares access options and proposes supervision, responsibilities, risks and escalation for a possible HSC Physics Mechanics activity.
- [Consent and withdrawal](docs/research/PILOT_CONSENT_AND_WITHDRAWAL_DRAFT_V1.md) separates institutional, guardian and student permissions, voluntary participation and withdrawal. It is not approved for distribution.
- [Data minimization and retention](docs/research/PILOT_DATA_MINIMIZATION_AND_RETENTION_V1.md) maps candidate fields to purposes, restricted access and deletion questions. No retention period or provider is approved.
- [Go/no-go checklist](docs/research/PILOT_GO_NO_GO_CHECKLIST_V1.md) records **`PAUSE`** for a live pilot. This is not a P0-9 decision, legal clearance or authorization to recruit, contact students or collect real student data.

**Open question:** Contributors must identify accountable owners and qualified reviewers. Board, cohort, curriculum and content review, supervised access, permissions, safeguarding, privacy/security controls, retention/deletion rules and independent diagnostic evaluation remain unresolved. [P0-7](TASKS.md) stays in progress; P0-8 metrics and P0-9 exit review remain open. No application behavior or dependencies changed.

## P0-1 source register — historical pre-sprint audit

Before the 29 Dec 2026 research sprint, the [project source register](docs/research/SOURCE_REGISTER.md) audit counted 20 distinct external references and six separate unverified leads across the Phase 0 plan and six research documents. That historical count excludes the new C1-C10 and R14-R18 records now indexed in the register. The pre-sprint audit preserved November/December access limits and was not a live source recheck. Named owners and follow-up remain unresolved; no student validation, teacher approval or Phase 0 exit is implied.

## Research sprint checkpoint — 29 Dec 2026

**Verified repository fact:** branch `docs/phase-0-research-sprint` is pushed and based on fetched `origin/main` at `8d4ea447801d32e850a0f8594f90b2a7c5a1397b`. Research commit `28b0590` is included in [PR #21](https://github.com/mutassimalzeem/hsc-learning-intelligence/pull/21), which was subsequently merged into `main` at `9c0fa7e`. This handoff correction is also part of that PR. The worktree was clean at preflight. No application code, diagnostic behavior, dependencies, persistence, API or `.gitignore` changes were made.

- [P0-1 source register](docs/research/SOURCE_REGISTER.md) now records ten compared public product sources (C1-C10), one unavailable lead (C11), five new research records (R14-R18), updated U1-U4 dispositions, access methods, limitations, proposed role owners and proposed review dates. Named owners and follow-up are unresolved; P0-1 remains open.
- [P0-2 curriculum verification](docs/research/HSC_CURRICULUM_VERIFICATION_V1.md) treats HSC 2027 and 2028 separately and crosswalks the eight proposed nodes to the NCTB 2012 baseline. No board, cohort, applicable syllabus/amendments, examination structure, approved textbook edition or reuse rights were established; no teacher reviewed the mapping. P0-2 remains open.
- [P0-3 competitor analysis](docs/research/COMPETITOR_AND_SUBSTITUTE_ANALYSIS_V1.md) compares ten public alternatives. Vendor claims are not independently tested; the diagnosis-first differentiation hypothesis remains unproven. P0-3 remains open.
- [P0-4 learning-problem evidence](docs/research/HSC_PHYSICS_LEARNING_PROBLEM_EVIDENCE_V1.md) resolves U1/U2 to one Bangladesh-related undergraduate-perceptions study, leaves U3 unresolved, and partially matches U4 to a related Indonesian FCI paper with inconsistent abstract percentages. No Bangladesh HSC-specific learner study or local taxonomy validation was verified. P0-4 remains open.
- Documentation validation: `git diff --check` passed; relative Markdown file links and heading anchors in the changed documents resolve; scope review confirms six Markdown files only. No application tests were run because this is documentation-only work.

The [task board](TASKS.md) keeps P0-1 through P0-4 open/in progress and P0-9 incomplete. No student data were collected, no students or competitors were contacted, and no product, teacher approval, prevalence, pilot readiness or market-fit claim is made.

## Historical Git baseline — 18 Nov 2026

**Verified repository fact:** local branch `docs/reconcile-project-state`, based on `0c62587` (`Merge pull request #3 from nubay3t/Tahsin/Cursor_work`). After `git fetch origin`, `git rev-list --left-right --count main...origin/main` returned `0 0`. This is a base-commit snapshot; documentation edits are uncommitted. The pre-existing `.gitignore` addition `*.gdoc` belongs to the user and is excluded from this task.

Git history records diagnostic work through merges #1 (`2c676b7`) and #2 (`7d424e9`), and frontend work through #3 (`0c62587`). Frontend and backend files are tracked in main; earlier claims that they were absent or untracked were stale. No commit, push or PR is authorized for this documentation task.

Repository visibility was independently checked through GitHub metadata on 18 Nov 2026: `private: false`, `visibility: public`. The user explicitly intends to keep it public for now. Do not publish sensitive information or infer visibility from package.json's `private` field.

## Implemented frontend

**Verified repository fact:** Vite, React, TypeScript and React Router client in `frontend/`; Vitest, Testing Library, jsdom and playwright-core are declared development dependencies. `package.json` defines dev, build, preview and test scripts. Build runs TypeScript checking and Vite. Shared components include shell/header/footer, buttons, fields, status banners, evidence lists, progress and pathway displays.

| Routes | Current behavior |
| --- | --- |
| `/learning` | Fixture introduction |
| `/learning/forces-and-motion/diagnostic` | One question, selection gating and simulated save/offline retry; not a multi-question assessment |
| `/learning/forces-and-motion/report`, `/practice`, `/check` under the same learning topic | Fixture report, worked practice and transfer result; no inference or mastery calculation |
| `/learning/history` | Local fixture search/filter and expandable evidence |
| `/resources`, `/help` | Fixture resource search and FAQ; resource text, tutor messaging and support delivery are not connected |
| `/tutor`, `/tutor/assignments/balance-while-moving` | Example cohort patterns and static assignment progress |

Exact route definitions are in `frontend/src/routes/paths.ts` and `App.tsx`. Secondary student responses/revisit/review-activity and tutor resources/help/recipients/preview/completions/reminders/evidence routes render `Unavailable`. Root and unknown paths redirect to learning. Open `/tutor` directly for the tutor shell.

`learningClient.ts` reads `exampleLearning.ts`; `saveResponse` does not persist. `privacy.ts` hides fixture patterns below five responses, but raw fixtures are shipped to the client. This is not a security boundary. Diagnostic Continue can navigate to the fixture report after a save error. Help comfort settings use sessionStorage; there is no account or session authorization.

## Backend prototype and limits

**Verified repository fact:** three Python source/test files: `backend/app/domain/diagnosis.py`, `sample_data.py`, and `backend/tests/test_diagnosis.py`. Dataclasses describe items, attempts and results. `diagnose` groups mapped answers, counts distinct question IDs, and emits `insufficient_evidence`, `mixed_evidence` or `pattern_supported_for_review`. Defaults of two questions and ratio 0.67 are prototype parameters, not validated diagnostic thresholds.

The ratio denominator is distinct questions with mapped misconception evidence for the concept, not all attempted questions. Unknown items and unmapped answers are ignored. No result is not proof of mastery or absence of a gap. Repeated conflicting answers and threshold validity need later evaluation. `sample_data.py` uses a bare `from diagnosis` import; it is not wired into an application entry point.

No FastAPI app, API endpoints, database integration, migrations, authentication, server-side authorization, consent service, frontend/backend integration or LLM integration exists. Architecture and data-model documents are proposals. No Docker setup or GitHub Actions workflow is tracked.

## Test inventory and this task's results

**Verified repository fact:** three backend test functions cover same-hypothesis support, one-question insufficiency and unmapped answers. They do not establish diagnostic validity, mixed-evidence correctness, calibration or security.

Frontend has five test files with 21 declared cases: button/banner states, contrast, fixture privacy threshold, student/tutor copy and interactions, supporting-page navigation/filtering/help behavior. Browser checking is a separate script. These tests do not exercise a backend or prove learning outcomes.

Commands actually attempted on 18 Nov 2026:

- From root: `.\venv\Scripts\python.exe -m pytest backend/tests -q` — exit 1, `No module named pytest`.
- From `frontend/`: `npm test` — exit 1, no active Node.js version configured.

No tests passed in this task; neither suite reached test execution. No dependency installation, build or browser check was performed. Historical test claims in the previous handoff are not current validation evidence. See README for normal setup commands.

## Unresolved decisions and next tasks

**Open question:** current Bangladesh HSC board/exam cohort/syllabus and textbook edition; Mechanics sub-scope; Bangla/English/bilingual content; qualified Physics reviewer and pilot access; evidence/abstention thresholds; baseline and success thresholds; consent/retention/access policies. Existing `clearstep.`/Year 9 fixture copy does not resolve HSC branding or curriculum scope.

**Working hypothesis:** diagnosis-first feedback may improve clarity and repair. No representative student evidence, teacher approval, pilot findings or commercial validation is recorded here.

Follow the [task board](TASKS.md) and [Phase 0 execution plan](docs/PHASE_0_EXECUTION_PLAN.md): assemble a dated source register, verify syllabus, compare competitors/substitutes, collect problem evidence, draft a provisional concept map/taxonomy, evaluate diagnostic feasibility, and prepare consent/pilot metrics. Interviews are optional follow-up, not prerequisites for desk research. Qualified curriculum/content review remains a gate. Restore local test runtimes before engineering validation; do not begin broad backend implementation before the discovery gates.

## Documentation milestone — 2 Dec 2026

Following PR #4 (`8bbffa9` on GitHub `main`; local taxonomy commit `1432e1e`), local branch `docs/assessment-specification-v1` adds [Assessment item specification v1](docs/research/ASSESSMENT_ITEM_SPECIFICATION_V1.md), [Mechanics assessment blueprint v1](docs/research/MECHANICS_ASSESSMENT_BLUEPRINT_V1.md) and [Synthetic diagnostic benchmark v1](docs/research/SYNTHETIC_DIAGNOSTIC_BENCHMARK_V1.md). All three documents remain provisional drafts: pilot board/year/syllabus applicability, approved textbook edition/rights, Bangla/English terminology, qualified Physics teacher review, blinded synthetic evaluation, diagnostic thresholds and pilot consent/safety approvals all remain open. No application code, scoring logic, dependencies or `.gitignore` edits were altered for this documentation milestone.

## Immutable diagnostic interpretation contracts v1

Branch `feat/diagnostic-interpretation-contracts` adds `backend/app/domain/diagnostic_interpretation.py` and `backend/tests/test_diagnostic_interpretation.py`; updates `docs/BACKEND_CONTRACTS_V1.md` section 7, `TASKS.md` and `HANDOFF.md`. Frozen `EvidenceLink`, `PrerequisiteFlag`, `DiagnosticNextStep`, `Hypothesis`, `ConceptDiagnosis` and `DiagnosticInterpretation` preserve supplied alternatives, contradictions and abstention in separate baseline or post-intervention snapshots. Manual examples test representation only, not inference or validity.

Pytest: 58 interpretation, 73 evidence, 64 item and 49 misconception tests passed; 334 passed in the full suite. Deferred: reference and exposure resolution, persistence, diagnostic rules, teacher adjudication, confidence, mastery, blinded evaluation and remaining fixtures (including the four missing exact-version mappings for SDB-MEC-03/05).

## Response-pinned assessment validation

`IdentifiedDiagnosticEvidence` associates an unchanged raw observation with a caller-supplied response ID. `validate_assessment_against_evidence` checks that ID, the assessment item ID/version and the existing pinned evidence checks. Matching references do not establish database or learner identity, ownership, persistence or judgment accuracy. No scoring or interpretation was added; the four SDB-MEC-03/05 mappings remain unresolved.

## Explicit diagnostic assessment contracts v1

Branch `feat/diagnostic-assessment-contracts` adds `backend/app/domain/diagnostic_assessment.py` and `backend/tests/test_diagnostic_assessment.py`; updates `docs/BACKEND_CONTRACTS_V1.md` and `TASKS.md`. Frozen assessment records preserve externally supplied selected-response and constructed-reasoning judgments against a response and exact item version. `not_assessed`, `unclear` and `contradictory` remain distinct; no answer-key comparison, reasoning classification or diagnostic hypothesis is produced.

Pytest: 49 assessment, 73 evidence, 58 interpretation, 64 item and 49 misconception tests passed; 383 passed in the full suite. Deferred: assessment-source policy, component-level review provenance, reference resolution, persistence, teacher adjudication, diagnostic rules, confidence, mastery and the four exact-version option mappings for SDB-MEC-03/05. No teacher approval or diagnostic validity is claimed.

## Version-pinned evidence validation

After constructing raw evidence, callers can pass the authoritative `ItemVersion` to `validate_evidence_against_item` in `backend/app/domain/diagnostic_evidence.py`. It checks exact provenance (including node order) and distinct machine keys from that version only. It never reads the answer key or judges reasoning. The tests use synthetic item definitions, not approved items or benchmark mappings. `SDB-MEC-03` and `SDB-MEC-05` remain partial until the four exact-version mappings below are available. Teacher review and diagnostic validity remain open.

## Synthetic raw observation coverage after PR #14

`SDB-MEC-01` and `SDB-MEC-02` have complete raw `DiagnosticEvidence` fixtures. [Benchmark §8](docs/research/SYNTHETIC_DIAGNOSTIC_BENCHMARK_V1.md) cases `SDB-MEC-03` (P2/T3) and `SDB-MEC-05` (P4 screener/T2 target) have **partial** coverage: four separate immutable test records preserve provenance, stage, no exposure and verbatim reasoning. Part 1 display text is fixture metadata only.

An answered `mcq_plus_constructed_reason` requires one machine key. Neither the benchmark nor a pinned placeholder definition supplies the four label-to-key mappings at `v0.0.0-placeholder`. In particular, `Nonzero rightward net force` on T2 `PLACEHOLDER-03` cannot borrow `B` from `PLACEHOLDER-01`. A missing mapping is not a skipped response. Next decision: establish an authoritative synthetic option map for each exact item/version before constructing full records. No production contract change was made.

Arithmetic versus conceptual error, prerequisite failure and withholding `MEC-T2-001` are future interpretation expectations, not observations or validated findings. No teacher adjudication or empirical evaluation is claimed.

## Diagnostic evidence contracts — 29 Dec 2026

PR #13 integrated item misconception references with the provisional catalogue. [Diagnostic evidence v1](docs/BACKEND_CONTRACTS_V1.md#63-response-raw-observation) now preserves pinned item provenance, independent selection and raw reasoning, explicit uncertainty reports and stage/exposure context. `backend/tests/test_diagnostic_evidence.py` covers raw observations for `SDB-MEC-01` and `SDB-MEC-02`, not their diagnostic outcomes. The second case's incompatibility is a benchmark expectation, not a text classification.

The prototype remains unchanged. Remaining fixtures, exposure partitioning, scoring and diagnosis are deferred. Placeholder verification, qualified Physics teacher review, blinded adjudication and empirical evaluation remain open; no validation or live learner use is implied.

## Misconception catalogue note — 7 Dec 2026

Branch `feat/misconception-library` implements the pure-Python immutable catalogue in `backend/app/domain/misconceptions.py` (`MisconceptionRecord`, `MisconceptionCatalogue`, `MECHANICS_MISCONCEPTION_CATALOGUE`) and unit tests in `backend/tests/test_misconceptions.py`. All 12 seeded entries mirror [Taxonomy v1](docs/research/MECHANICS_MISCONCEPTION_TAXONOMY_V1.md) verbatim with `status = provisional` and `merged_into = None`, using `ValidationError`, `ConflictError`, and `NotFoundError` from `backend/app/domain/errors.py`. Lifecycle statuses remain proposed (`Q-Z2`), `items.py` and `curriculum.py` were intentionally left unchanged for a separate integration step, and no teacher approval, empirical prevalence claim, persistence, review workflow, or diagnostic inference is implemented.
