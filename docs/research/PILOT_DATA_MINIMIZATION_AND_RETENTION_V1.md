# Pilot Data Minimization and Retention v1

- **Version:** 1.0.0-draft
- **Date:** 30 December 2026
- **Status:** Provisional — privacy, legal, safeguarding and technical review required
- **Workstream:** P0-7 — Pilot readiness
- **Pilot decision:** `PAUSE` — no recruitment, student contact or real student-data collection

## 1. Purpose and limits

This draft asks what a supervised HSC Physics Mechanics activity would need to record, who would need access and when each record could be removed. It is not an approved policy, legal determination, database schema or implementation. No hosting environment, provider, retention period or deletion guarantee has been approved.

Use synthetic examples only. Keep real records, permission documents, identifiers, screenshots and private correspondence out of this public repository, issues, pull requests, fixtures, development tools and external research or AI tools.

**Working hypothesis:** A participant code and a small set of versioned observations might support an independent follow-up without attaching names to answers. If a metric can be calculated without linking sessions, omit the link. If a field cannot be justified against the reviewed activity or P0-8 evaluation question, omit the field or narrow the activity.

## 2. Candidate minimum data inventory

Every row is a proposal for review, not a collection list. Treat linked records as personal data even when coded. Proposed readers need a specific approved purpose; no role receives blanket access. The last column gives a **review trigger**, not permission to retain until that event. Exact periods, exceptions and disposal methods remain open for every row.

| Category and sensitivity | Candidate minimum fields | Purpose | Proposed access | Retention and deletion review |
| --- | --- | --- | --- | --- |
| Account and access — restricted | Random pilot code, role, active status; separate identity link only if essential | Limit access and locate records for requests | Designated access administrator; identity link separately restricted | On withdrawal or pilot close, disable access; remove the link once approved follow-up and rights requests no longer require it. |
| Consent and withdrawal — highly restricted | Code, permission type, purpose, notice version, decision, verification status and effective date | Check each permission independently and stop unauthorized use | Designated permission reviewer; activity receives only the necessary eligibility decision | On change, expiry or withdrawal, invalidate the affected permission. Review any need for a separate minimal proof record. |
| Tutor and cohort — restricted | Tutor code, cohort code, membership and validity window | Limit supervision to current assignments | Access administrator and assigned supervisor for permitted scope only | Revoke on reassignment or departure; remove obsolete mappings under the reviewed schedule. |
| Raw assessment — restricted; free text higher risk | Code if needed, item ID/version, stage, exposure, response status, selection and only necessary reasoning | Distinguish baseline, independent transfer and delayed evidence | Student's own permitted view; assigned qualified reviewer for approved cases | At withdrawal or end of review, assess deletion of responses, reasoning and linked copies. |
| Assessment and diagnostic interpretation — restricted | Evidence reference, separate judgment, review or rule version, uncertainty, contradiction or abstention | Explain a reviewed finding without turning it into a permanent label | Assigned reviewer; student sees only approved feedback | On source correction, removal or expiry, restrict stale results and review correction, recomputation or deletion. |
| Intervention and follow-up — restricted | Code if needed, activity version, completion status, follow-up window and independent response reference | Separate exposure from later checks | Student's own permitted view and approved evaluation role | At withdrawal or window close, review links and delete unnecessary history. |
| Evaluation and analytics — disclosure risk | Approved group counts, denominators, missingness and window; no raw text | Assess feasibility under P0-8 | Evaluation owner; only reviewed, suppressed summaries for authorized recipients | At each release and study close, review re-identification and whether to recompute, suppress or remove results. |
| Support and safeguarding — highly restricted | Case reference, issue type, affected content version, necessary action and status | Provide support and contain harm | Assigned safeguarding staff only; share minimal technical details for correction | At case closure or withdrawal, review any duty to preserve limited evidence separately from learning records. |
| Security and audit — restricted | Event type, scoped reference, time and outcome | Investigate access or deletion failures | Designated technical or incident reviewer | Review at incident closure and log expiry; remove unnecessary event links and copies. |

## 3. Data to exclude by default

- Do not ask for names, contact lists, exact birth dates, government or school identifiers, home addresses, precise location, photographs, recordings, biometrics or family circumstances in the learning activity. Review any essential age or guardian verification separately; prefer a verification outcome over identity documents.
- Prefer structured responses. If reasoning is essential, prompt only for Physics reasoning, discourage personal details, limit length and define how accidental disclosures will be restricted and handled. Do not copy verbatim answers into support tickets or analytics.
- Exclude unrelated grades, sensitive demographic profiling, advertising identifiers, session replay and unnecessary device tracking. No sale, unrelated advertising, public ranking, model training or automatic reuse for research or publication.

## 4. Proposed data flow and controls

1. **Permission and access:** Keep any identity-to-code key separate from learning records, with narrower access. A code is pseudonymous, not anonymous. Check permission for the intended purpose before access and again after any change.
2. **Learning activity:** Authenticate private access and authorize every request server-side. Deny access by default; restrict students to their own permitted information and tutors to current assigned cohorts and approved details. Review encryption in transit and at rest, environment separation and revocation before use.
3. **Review:** Keep observations, judgments and provisional interpretations distinct. Preserve the item version and stage needed to challenge a result; do not retain extra raw material merely because a [diagnostic contract](../BACKEND_CONTRACTS_V1.md) can represent it.
4. **Reporting:** Withhold small or identifiable groups and combinations of filters or overlapping reports that could reveal a student. Require reviewed suppression rules before any release. Do not deliver hidden raw records to a client.
5. **Operations:** Restrict logs, exports, caches, backups and access to support systems. Exclude credentials, tokens, full answers and unnecessary identifiers from logs. Track where copies go, who can remove them and how removal is verified.

**Verified repository fact:** At `9c0fa7e` (checked 30 December 2026), [fixture privacy logic](../../frontend/src/fixtures/privacy.ts) filters display at five responses. Five is not an approved privacy threshold, evidence of anonymity or server-side authorization.

## 5. Hosting and third parties

**Open question:** The technical owner and privacy/legal reviewer must map each proposed transfer, including hosting, backups, analytics, support, subprocessors and any AI service. Record the recipient, necessary fields, purpose, region and transfer conditions, access, security, retention, training or reuse settings, incident obligations and verifiable deletion route. Review applicable requirements for Bangladesh and any other relevant jurisdiction before selecting a provider.

No transfer is approved. Prefer reviewed static explanations and no external AI processing. Removing names alone does not make a student's reasoning safe to share. If a provider cannot meet the approved requirements, exclude it or pause the affected activity.

## 6. Retention, requests and withdrawal

Before collecting anything, the privacy/legal reviewer and accountable owner must agree a schedule per category and copy: purpose, start event, maximum duration, review date, deletion method, responsible operator, permitted exception and expiry, and proof of completion. An unresolved period blocks collection; it does not mean indefinite storage.

1. Provide accessible channels to request access, correction, withdrawal or deletion. Stop participation on request. Verify authority proportionately before disclosing or changing records.
2. Restrict further affected use. Trace the code through source records, interpretations, membership, reports, exports, logs, backups and provider copies **before** destroying the lookup needed to find them.
3. Correct or remove affected records under the approved rules. Check derived feedback and reports separately. Do not assume aggregates are anonymous or that withdrawal automatically erases all historical data.
4. Restrict any justified exception to its own purpose, owner and expiry. Define backup expiry and restoration checks so removed records cannot silently return to use. Confirm downstream action or escalate incomplete deletion.
5. Explain the outcome, remaining limits and complaint route through an approved channel. Keep only necessary evidence of the action. An unresolved failure requires containment and review before resumption.

## 7. Evidence still required

**Open question:** No accountable appointments or approved schedules are recorded here. The project owner must assign responsibility. Privacy and safeguarding reviewers must check the inventory against the participant notice and permissions. The technical owner must demonstrate access restrictions, withdrawal, correction, deletion and restore handling with synthetic cases. The evaluation owner must justify each linkage and reporting rule. Record unresolved risks in the [go/no-go checklist](PILOT_GO_NO_GO_CHECKLIST_V1.md).

## 8. Related documents

- [Pilot Readiness and Student Safety](PILOT_READINESS_AND_STUDENT_SAFETY_V1.md)
- [Pilot Consent and Withdrawal Draft](PILOT_CONSENT_AND_WITHDRAWAL_DRAFT_V1.md)
- [Phase 0 Execution Plan](../PHASE_0_EXECUTION_PLAN.md)
- [Privacy and Student Safety](../PRIVACY_AND_STUDENT_SAFETY.md), [Security Requirements](../SECURITY.md) and [AI and LLM Policy](../AI_AND_LLM_POLICY.md)
