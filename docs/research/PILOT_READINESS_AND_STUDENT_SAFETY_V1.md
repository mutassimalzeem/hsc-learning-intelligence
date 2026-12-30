# Pilot Readiness and Student Safety v1

- **Version:** 1.0.0-draft
- **Date:** 30 December 2026
- **Status:** Provisional — awaiting review by contributors and qualified reviewers
- **Pilot decision:** `PAUSE` — no recruitment, student contact or real student-data collection
- **Workstream:** P0-7 — Pilot readiness
- **Candidate product scope:** Bangladesh HSC Physics 1st Paper — Mechanics
- **Evidence framework:** Phase 0 Execution Plan

## 1. Objective

Prepare the requirements for a possible future supervised feasibility pilot of the diagnosis-first learning system.

The proposed pilot would investigate whether a reviewed diagnostic-learning loop can be delivered safely, practically and clearly to eligible students.

The pilot is intended to investigate feasibility, not establish commercial success or definitive learning effectiveness.

### Evidence status

**Verified repository fact:** At `9c0fa7e` (checked 30 December 2026), the [task board](../../TASKS.md) records provisional curriculum research, misconception definitions, assessment specifications, synthetic diagnostic evidence contracts and fixture-based frontend screens.

**Working hypothesis:** A narrow diagnostic-learning activity may help identify student reasoning difficulties and support targeted learning.

The [assessment blueprint](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md) proposes ways to distinguish competing explanations. If independent reviewers cannot distinguish a misconception from guessing, language difficulty or a calculation slip, use general practice rather than a specific label.

**Open question:** Whether the proposed system is scientifically accurate, educationally useful, operationally feasible and appropriate for real HSC students.

## 2. Current readiness boundary

The repository currently contains foundations for representing diagnostic observations and externally supplied assessments.

It does not establish:

- Validated automated misconception detection.
- Approved diagnostic thresholds.
- Teacher-reviewed assessment content.
- Approved student-facing interventions.
- Student authentication and authorization.
- Consent management.
- Secure student data persistence.
- An approved pilot environment.
- A complete student-support process.

Existing frontend fixtures and synthetic examples must not be interpreted as production readiness.

This document does not authorize student recruitment, student contact, data collection, deployment or live testing.

## 3. Candidate pilot learning loop

The following sequence is a proposal for a future reviewed pilot. Limit it to one teacher-reviewed Mechanics concept and its necessary prerequisites, not the full paper, exam grading, ranking or placement. Neither HSC 2027 nor HSC 2028 is selected. The interval for a separate delayed check remains open under P0-8.

| Stage                | Proposed activity                               | Current readiness                            |
| -------------------- | ----------------------------------------------- | -------------------------------------------- |
| 1. Participation     | Explain the activity and applicable permissions | Not implemented                              |
| 2. Onboarding        | Establish approved participant access           | Not implemented                              |
| 3. Diagnostic        | Present reviewed Mechanics questions            | Content review pending                       |
| 4. Response          | Capture selected answer and reasoning           | Synthetic contracts exist                    |
| 5. Interpretation    | Review evidence and uncertainty                 | Representation exists; inference unvalidated |
| 6. Intervention      | Present a reviewed explanation                  | Not approved                                 |
| 7. Independent check | Present a separate follow-up question           | Not approved                                 |
| 8. Reassessment      | Measure later understanding if justified        | Evaluation design pending                    |

### Interpretation safeguards

A future system must not:

- Treat a single wrong answer as proof of a misconception.
- Treat a correct answer as proof of mastery.
- Present provisional hypotheses as confirmed student characteristics.
- Generate unsupported scientific explanations.
- Reuse the same question as the only evidence of learning improvement.
- Hide uncertainty or contradictory evidence.

Where evidence is insufficient, the system should abstain from a specific diagnosis and use a neutral, reviewed learning response.

## 4. Candidate pilot access models

No access model has been selected.

| Model                        | Potential advantage                | Main limitation                          | Required review                                      |
| ---------------------------- | ---------------------------------- | ---------------------------------------- | ---------------------------------------------------- |
| Institution-supervised group | Structured educational supervision | Institutional approval and scheduling    | Institutional authority and qualified educator       |
| Tutor-supervised group       | Direct observation and support     | Tutor availability and access boundaries | Tutor suitability and safeguarding                   |
| Independent opt-in students  | Flexible participation             | Weaker immediate supervision             | Age, permission, support and withdrawal requirements |

The preferred access model should be selected only after permissions, supervision, curriculum applicability and support capacity are established.

Historical planning estimates of 30–50 students and 3–5 tutors are not approved recruitment targets and do not establish statistical sufficiency.

## 5. Candidate participant eligibility

Proposed considerations:

- The applicable HSC cohort and curriculum must be verified.
- Participation must be voluntary.
- Age-appropriate permission requirements must be established by an appropriately qualified reviewer.
- Participants must have access to an approved learning alternative where appropriate.
- Withdrawal must not result in academic punishment.
- Accessibility and language requirements must be considered.
- Participants must have a clear route to request support.

No student should be contacted or enrolled under this document.

## 6. Proposed roles and accountability

These are proposed roles, not confirmed appointments.

| Role                       | Proposed responsibility                             | Status      |
| -------------------------- | --------------------------------------------------- | ----------- |
| Project owner              | Overall pilot accountability and decision ownership | Unassigned  |
| Qualified Physics reviewer | Curriculum, questions, answer keys and explanations | Unconfirmed |
| Privacy/legal reviewer     | Applicable participation and data requirements      | Unconfirmed |
| Safeguarding owner         | Harmful-content response and escalation             | Unassigned  |
| Technical owner            | Access control, security and data handling           | Unassigned  |
| Teacher/tutor supervisor   | Approved participant supervision and support        | Unconfirmed |
| Evaluation owner           | Measurement design and interpretation of results    | Unassigned  |

One person may hold multiple roles only if appropriate capacity and responsibilities are explicitly reviewed.

## 7. Student safety risk register

All safeguards below are proposals awaiting review.

| Risk                             | Potential harm                                 | Proposed prevention                        | Detection and response                        | Owner role         |
| -------------------------------- | ---------------------------------------------- | ------------------------------------------ | --------------------------------------------- | ------------------ |
| Incorrect scientific explanation | Reinforced misunderstanding                    | Qualified content review                   | Report, withdraw and correct content          | Physics reviewer   |
| False diagnostic conclusion      | Incorrect student self-perception              | Multiple evidence sources and abstention   | Review evidence and suspend unsupported claim | Evaluation owner   |
| Overconfident feedback           | Student assumes result is definitive           | Neutral uncertainty-aware language         | Review flagged feedback                       | Physics reviewer   |
| Permanent ability labelling      | Reduced confidence or motivation               | Avoid fixed ability labels                 | Remove harmful wording                        | Safeguarding owner |
| Harmful generated content        | Emotional or educational harm                  | Reviewed content and restricted generation | Stop affected activity and escalate           | Safeguarding owner |
| Curriculum mismatch              | Incorrect exam preparation                     | Verify cohort and syllabus                 | Suspend affected material                     | Physics reviewer   |
| Unauthorized student access      | Privacy or confidentiality breach              | Server-side authorization                  | Restrict access and investigate               | Technical owner    |
| Unauthorized tutor access        | Exposure of another student's information      | Explicit cohort membership boundaries      | Revoke access and review incident             | Technical owner    |
| Personal data exposure           | Privacy harm                                   | Data minimization and access restrictions  | Contain and escalate incident                 | Technical owner    |
| Participation pressure           | Loss of meaningful choice                      | Voluntary participation and alternatives   | Accept withdrawal and review pressure         | Safeguarding owner |
| Inaccessible activity            | Unequal educational access                     | Accessibility and language review          | Provide appropriate support or alternative    | Project owner      |
| Missing support route            | Unresolved harmful feedback                    | Assign accountable support owner           | Pause activity until support is available     | Safeguarding owner |
| Third-party AI exposure          | Uncontrolled processing of student information | Review provider and data flow before use   | Suspend unapproved transfer                   | Privacy reviewer   |
| Repeated diagnostic errors       | Systematic educational harm                   | Independent evaluation before use          | Pause affected diagnostic functionality       | Evaluation owner   |

## 8. Proposed incident and escalation workflow

1. Receive a report or identify a potential safety issue.
2. Stop or isolate the affected activity where necessary.
3. Prevent further exposure or processing where possible.
4. Preserve only the minimum necessary incident evidence securely.
5. Notify the appropriate accountable role through an approved channel.
6. Arrange appropriate student support.
7. Review and correct or withdraw unsafe content.
8. Record the decision without unnecessary personal information.
9. Determine whether activity may resume.

No incident-reporting infrastructure or approved escalation process is claimed by this draft.

## 9. Dependencies

A future pilot depends on:

- Verified HSC board, cohort and syllabus.
- Qualified Physics teacher review.
- Reviewed diagnostic questions and answer keys.
- Reviewed misconception evidence requirements.
- Reviewed student-facing explanations.
- Independent diagnostic feasibility evaluation.
- Appropriate participation permissions.
- Approved consent and withdrawal procedures.
- Privacy and security review.
- Accountable safeguarding ownership.
- Restricted student and tutor access.
- Approved data retention and deletion procedures.
- Defined evaluation metrics under P0-8.
- Recorded contributor and qualified-reviewer decision under P0-9.

## 10. Open questions

| Question                                     | Proposed owner role          | Required evidence                              | Status |
| -------------------------------------------- | ---------------------------- | ---------------------------------------------- | ------ |
| Which HSC cohort and board will be targeted? | Project owner                | Official curriculum and board notices          | Open   |
| Who will review Physics content?             | Project owner                | Confirmed qualified reviewer and review record | Open   |
| Which pilot access model is appropriate?     | Project owner                | Access and supervision assessment              | Open   |
| Which permissions are applicable?            | Privacy/legal reviewer       | Applicable requirements and review             | Open   |
| Who handles harmful-content reports?         | Safeguarding owner           | Assigned owner and approved process            | Open   |
| Which diagnostic claims can safely be shown? | Evaluation owner             | Independent diagnostic evaluation              | Open   |
| What data must be retained?                  | Privacy reviewer             | Purpose, retention and deletion review         | Open   |
| Can third-party AI processing be used?       | Privacy and technical owners | Provider and data-flow review                  | Open   |
| What learning outcomes should be measured?   | Evaluation owner             | P0-8 evaluation protocol                       | Open   |

## 11. Review and exit criteria

This draft becomes review-ready when the following are documented:

- Candidate pilot scope and exclusions.
- Proposed access models and limitations.
- Student safety risks and response proposals.
- Accountable role definitions.
- Curriculum and content dependencies.
- Consent and data-governance dependencies.
- Explicit blockers to live participation.

Completing this document does not mean that the pilot itself is approved.

## 12. Related documents

- [Phase 0 Execution Plan](../PHASE_0_EXECUTION_PLAN.md)
- [Privacy and Student Safety](../PRIVACY_AND_STUDENT_SAFETY.md)
- [Security Requirements](../SECURITY.md)
- [Curriculum Verification](HSC_CURRICULUM_VERIFICATION_V1.md)
- [Assessment Blueprint](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md)
- [Synthetic Diagnostic Benchmark](SYNTHETIC_DIAGNOSTIC_BENCHMARK_V1.md)
- [Pilot Consent and Withdrawal Draft](PILOT_CONSENT_AND_WITHDRAWAL_DRAFT_V1.md)
- [Pilot Data Minimization and Retention](PILOT_DATA_MINIMIZATION_AND_RETENTION_V1.md)
- [Pilot Go/No-Go Checklist](PILOT_GO_NO_GO_CHECKLIST_V1.md)
