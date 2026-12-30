# Pilot Go/No-Go Checklist v1

- **Version:** 1.0.0-draft
- **Date:** 30 December 2026
- **Status:** Provisional — not an approval record
- **Workstream:** P0-7 — Pilot readiness
- **Current recommendation for a live pilot:** `PAUSE`

No recruitment, student contact, distribution of draft consent materials, real student-data collection, deployment or live testing is authorized. The proposed scope is a possible supervised Bangladesh HSC Physics 1st Paper Mechanics feasibility activity. No board, cohort, institution, recruitment target or access route has been selected.

## 1. How to use this checklist

**Verified repository fact:** At `9c0fa7e` (checked 30 December 2026), the [Phase 0 plan](../PHASE_0_EXECUTION_PLAN.md) separates P0-7 readiness planning, P0-8 metrics and P0-9 exit review. Even Phase 0 exit does not authorize a live pilot.

**Working hypothesis:** A supervised activity might be feasible if the following evidence can be established. These are proposed gates, not completed checks. If safety, permission or educational quality cannot be demonstrated, keep the work synthetic, narrow it or stop.

For each check, record the responsible person, qualified reviewer where applicable, evidence reference and version, review date, finding, unresolved risk and next action. Use a restricted review record for sensitive evidence; never put participant details or permission records in this repository. A proposal, passing unit test, fixture screen or merged PR does not close a gate. Missing, disputed or outdated evidence keeps the affected activity paused.

## 2. Evidence required before live activity

### Curriculum and educational safety — project owner and qualified Physics teacher

- [ ] Verify board, exam year, candidate status, applicable syllabus and amendments, approved textbook edition, language and reuse rights. Keep HSC 2027 and HSC 2028 separate in the [curriculum review](HSC_CURRICULUM_VERIFICATION_V1.md).
- [ ] Select one bounded concept and necessary prerequisites. Record teacher dispositions on objectives, exclusions, questions, answer keys, distractors, reasoning rubrics, explanations and accessibility.
- [ ] Review the intervention, distinct independent transfer task and delayed check. Exclude exam grading, ranking, permanent ability labels and unsupported generated advice.

### Diagnostic feasibility — evaluation owner and independent qualified reviewers

- [ ] Verify exact item versions and response mappings, including the unresolved mappings for `SDB-MEC-03` and `SDB-MEC-05` in the [benchmark work](../../HANDOFF.md). Do not use placeholder items with students.
- [ ] Obtain blinded independent judgments on held-out synthetic cases; preserve disagreement, adjudication and limitations. Evaluate false positives, false negatives, coverage, abstention and alternative explanations before considering any claim.
- [ ] Review evidence and pause thresholds, neutral feedback and the human review route. Check duplicate, contradictory, ambiguous and insufficient evidence. Separate baseline from exposed and follow-up responses. Neither one error nor a correct answer establishes a diagnosis or mastery.

### Access and accountability — project owner and supervising educator

- [ ] Name accountable project, Physics, privacy/legal, safeguarding, supervision, technical and evaluation owners. Confirm qualifications, capacity, escalation coverage and who can pause and resume activity.
- [ ] Select a supervised access route. Document institutional authority, eligibility, session duration, language, accommodations, learning alternative and sample justification. Historical planning ranges are not targets.
- [ ] Confirm an approved environment and supervision plan. Test how students can obtain help, decline or leave without pressure or academic disadvantage.

### Permission and withdrawal — privacy/legal reviewer and safeguarding owner

- [ ] Obtain qualified review for Bangladesh and other applicable jurisdictions. Establish which institutional, guardian and student permissions apply, who verifies them and what each permits. Approve the route and materials before any contact.
- [ ] Review age-appropriate participant information covering risks, uncertainty, data use, recipients, retention, alternatives, complaints and withdrawal. Keep optional research and external reporting separate from participation.
- [ ] Demonstrate with synthetic records that absent, disputed, expired or withdrawn permission blocks the affected use. Verify required permissions before each applicable activity. Test stopping, access restrictions, historical-data handling and communication of outcomes.

### Privacy and security — technical owner and privacy/legal reviewer

- [ ] Approve the minimum field inventory, purpose and visibility per category, pseudonymization and separate identity handling. Agree specific retention, deletion and exception rules for all copies.
- [ ] Demonstrate authentication, server-side authorization, student isolation, tutor assignment and revocation, aggregate suppression and restricted exports using synthetic data. Do not adopt the frontend fixture threshold as policy.
- [ ] Review encryption, logs, backups, restoration, incident handling and access/correction/deletion requests, including derived records. Verify removal and failed-deletion escalation.
- [ ] Review hosting, providers, regional handling and any third-party or AI processing, including retention, training and deletion. Exclude unapproved transfers and use a reviewed non-AI alternative.

### Support and incident response — safeguarding owner and supervisor

- [ ] Confirm accessible support and independent complaint channels, response times, escalation contacts, student support and any required notifications. Provide a route to report incorrect or harmful content.
- [ ] Rehearse a harmful explanation, a confidentiality incident and a withdrawal request with synthetic examples. Document containment, limited incident records, corrective review and resumption authority.

### Evaluation and decision — evaluation owner, contributors and qualified reviewers

- [ ] **P0-8:** Agree a baseline/comparator, denominators, sample coverage, missing-data rules, measurement windows, success criteria and safety/stop thresholds before collecting outcomes. No numbers are approved here.
- [ ] **P0-9:** Review P0-2 through P0-8 evidence and record a reasoned decision, unresolved risks and the next bounded task. A Phase 0 decision is not permission to recruit.
- [ ] Obtain a separate, explicit decision from the accountable and applicable approving authorities for any future live scope. Record its limits and expiry. Verify individual permission separately; a project decision cannot substitute for it.

## 3. Decision rules

| Outcome | Meaning for the proposed scope |
| --- | --- |
| `GO` | Required evidence has been reviewed and the accountable decision-makers explicitly authorize only the specified next task. This checklist cannot grant that authority. |
| `NARROW` | Remove unsupported content, claims, data uses or access routes. Recheck the reduced scope; unresolved live gates still mean no student activity. |
| `PAUSE` | Evidence, safeguards, permissions or accountable owners are missing or uncertain. Keep live activity on hold pending resolution and fresh review. |
| `STOP` | Reject or end the proposed activity if risk is unacceptable or the approach cannot be justified. Arrange support and handle any retained records under reviewed rules. |

Do not average checks into a readiness score. A critical failure cannot be offset by unrelated completed checks.

## 4. Immediate pause and escalation

In any future authorized activity, stop the affected session or processing on a request to stop, suspected coercion, invalid permission, unsafe or misleading feedback, unauthorized access or disclosure, unapproved transfer, unavailable support, failed withdrawal handling or a breached safety threshold. Pause the wider activity if impact is unclear or systematic. Do not wait for a numeric threshold when someone may be at risk.

Protect and support the student, contain exposure, notify the appropriate safeguarding, privacy, technical or educational owner and preserve only necessary evidence securely. Review the cause and any notification obligations. Resume only after correction, verification and a documented decision by the responsible authorities; never override a student's refusal.

## 5. Current decision record — 30 December 2026

| Field | Draft assessment |
| --- | --- |
| Live pilot | **`PAUSE`** — planning recommendation, not a signed P0-9 decision. |
| Evidence available | [Readiness and safety proposal](PILOT_READINESS_AND_STUDENT_SAFETY_V1.md), [internal consent draft](PILOT_CONSENT_AND_WITHDRAWAL_DRAFT_V1.md), [data-handling proposal](PILOT_DATA_MINIMIZATION_AND_RETENTION_V1.md), [assessment blueprint](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md) and [synthetic benchmark](SYNTHETIC_DIAGNOSTIC_BENCHMARK_V1.md). |
| Open question | Who will take responsibility for each gate? Project contributors must confirm accountable owners, qualified reviewers and review dates. No appointments or approvals are recorded here. |
| Blocking evidence | Curriculum and cohort selection, content review, independent diagnostic evaluation, supervised access, permissions, safeguarding, privacy/security controls, retention/deletion rules, P0-8 and P0-9 remain unresolved. |
| Next review | Not scheduled. Prepare evidence for contributor and qualified review using desk research and synthetic material only. Revisit when evidence changes; do not infer approval from elapsed time. |
