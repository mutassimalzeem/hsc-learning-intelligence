"""Manually supplied synthetic values, not engine outputs or adjudicated labels."""

from dataclasses import FrozenInstanceError, replace

import pytest

from app.domain.diagnostic_interpretation import (
    ConceptDiagnosis,
    DiagnosticInterpretation,
    DiagnosticNextStep,
    EvidenceLink,
    EvidencePartition,
    EvidenceRole,
    Hypothesis,
    HypothesisStatus,
    NextStepKind,
    OutcomeStatus,
    PrerequisiteFlag,
    PrerequisiteStatus,
)
from app.domain.errors import ValidationError
from app.domain.items import ErrorCategory


def _conceptual(record_id, misconception_id, links, *, status="candidate", competitors=()):
    return Hypothesis(
        hypothesis_record_id=record_id,
        error_category="conceptual_misconception",
        status=status,
        evidence_links=links,
        misconception_id=misconception_id,
        competing_hypothesis_record_ids=competitors,
    )


@pytest.fixture
def candidate():
    return _conceptual("h1", "MEC-T2-001", [EvidenceLink("r1", "supporting")])


@pytest.mark.parametrize("role", list(EvidenceRole))
def test_link_roles_are_preserved_without_a_score(role):
    link = EvidenceLink("r1", role.value, note="  synthetic metadata  ")
    assert link.role is role
    assert link.score_id is None
    assert link.note == "synthetic metadata"
    assert link.note not in repr(link)


@pytest.mark.parametrize("kind", list(NextStepKind))
def test_next_step_and_message_are_references(kind):
    step = DiagnosticNextStep(kind.value, "action-1")
    result = ConceptDiagnosis("P1", "insufficient_evidence", next_step=step, learner_message_key="template-1")
    assert result.next_step.kind is kind
    assert result.next_step.ref == "action-1"
    assert result.learner_message_key == "template-1"
    assert result.hypotheses == ()


@pytest.mark.parametrize("record, field, invalid", [
    (EvidenceLink("r1", "context"), "response_id", "  "),
    (EvidenceLink("r1", "context"), "response_id", " r1"),
    (EvidenceLink("r1", "context"), "score_id", ""),
    (EvidenceLink("r1", "context"), "note", []),
    (EvidenceLink("r1", "context"), "role", "unknown"),
    (PrerequisiteFlag("P2", "failed"), "concept_node_id", "P9"),
    (PrerequisiteFlag("P2", "failed"), "status", "passed"),
    (DiagnosticNextStep("teacher_review", "ref"), "kind", "assign_mastery"),
    (DiagnosticNextStep("teacher_review", "ref"), "ref", "\t"),
    (ConceptDiagnosis("T2", "mixed_evidence"), "concept_node_id", "T9"),
    (ConceptDiagnosis("T2", "mixed_evidence"), "outcome_status", "multiple_plausible_explanations"),
    (ConceptDiagnosis("T2", "mixed_evidence"), "learner_message_key", "MEC-T2-001"),
    (ConceptDiagnosis("T2", "mixed_evidence"), "learner_message_key", "generated message"),
    (ConceptDiagnosis("T2", "mixed_evidence"), "next_step", {}),
    (ConceptDiagnosis("T2", "mixed_evidence"), "hypotheses", [{}]),
    (ConceptDiagnosis("T2", "mixed_evidence"), "prerequisite_flags", ["P4"]),
])
def test_malformed_values_report_the_field(record, field, invalid):
    with pytest.raises(ValidationError) as exc:
        replace(record, **{field: invalid})
    assert exc.value.details[0].field == field


def test_rejected_input_is_not_in_error_or_details():
    private = "synthetic private input"
    with pytest.raises(ValidationError) as exc:
        EvidenceLink("r1", private)
    assert private not in str(exc.value)
    assert private not in repr(exc.value)
    assert private not in str(exc.value.to_dict())


def test_catalogue_reference_and_unresolved_competitor(candidate):
    hypothesis = replace(candidate, competing_hypothesis_record_ids=["external-1"])
    assert hypothesis.error_category is ErrorCategory.CONCEPTUAL_MISCONCEPTION
    assert hypothesis.misconception_id == "MEC-T2-001"
    assert hypothesis.competing_hypothesis_record_ids == ("external-1",)
    assert hypothesis.status is HypothesisStatus.CANDIDATE


@pytest.mark.parametrize("field, invalid", [
    ("hypothesis_record_id", ""), ("status", "approved"), ("error_category", "unknown"),
    ("misconception_id", None), ("misconception_id", "MEC-T2-999"),
    ("evidence_links", []), ("evidence_links", ["r1"]), ("evidence_links", None),
    ("competing_hypothesis_record_ids", ["h1"]), ("competing_hypothesis_record_ids", ["h2", "h2"]),
    ("competing_hypothesis_record_ids", [" "]), ("competing_hypothesis_record_ids", "h2"),
    ("competing_hypothesis_record_ids", {"h2": 1}),
])
def test_invalid_hypothesis_references_and_values(candidate, field, invalid):
    with pytest.raises(ValidationError) as exc:
        replace(candidate, **{field: invalid})
    assert exc.value.details[0].field == field


def test_nonconceptual_category_excludes_misconception_reference(candidate):
    alternative = replace(candidate, error_category="guessing", misconception_id=None)
    assert alternative.error_category is ErrorCategory.GUESSING
    with pytest.raises(ValidationError):
        replace(alternative, misconception_id=candidate.misconception_id)


@pytest.mark.parametrize("outcome, status", [
    (OutcomeStatus.TENTATIVE_HYPOTHESIS, HypothesisStatus.TENTATIVE),
    (OutcomeStatus.PATTERN_SUPPORTED_FOR_REVIEW, HypothesisStatus.SUPPORTED_FOR_REVIEW),
])
def test_supplied_review_status_is_preserved_without_counting_links(candidate, outcome, status):
    result = ConceptDiagnosis("T2", outcome.value, [replace(candidate, status=status.value)])
    assert result.outcome_status is outcome
    assert result.hypotheses[0].status is status
    assert result.next_step is None


def test_flags_do_not_create_hypotheses():
    result = ConceptDiagnosis("T2", "insufficient_evidence", prerequisite_flags=[PrerequisiteFlag("P4", "failed")])
    assert result.hypotheses == ()
    assert result.prerequisite_flags[0].status is PrerequisiteStatus.FAILED
    assert result.learner_message_key is None


def test_duplicate_hypothesis_ids_rejected_even_with_different_status(candidate):
    with pytest.raises(ValidationError):
        ConceptDiagnosis("T2", "mixed_evidence", [candidate, replace(candidate, status="withheld")])


def test_duplicate_prerequisite_nodes_are_not_silently_resolved():
    flags = [PrerequisiteFlag("P4", "failed"), PrerequisiteFlag("P4", "unverified")]
    with pytest.raises(ValidationError):
        ConceptDiagnosis("T2", "insufficient_evidence", prerequisite_flags=flags)


def test_snapshot_freezes_every_collection_and_nested_record():
    links = [EvidenceLink("r1", "supporting"), EvidenceLink("r2", "contradicting")]
    competitors = ["h2"]
    hypotheses = [_conceptual("h1", "MEC-T2-002", links, competitors=competitors)]
    flags = [PrerequisiteFlag("P3", "unverified")]
    diagnoses = [ConceptDiagnosis("T2", "mixed_evidence", hypotheses, flags)]
    snapshot = DiagnosticInterpretation("baseline", diagnoses)
    for source in (links, competitors, hypotheses, flags, diagnoses):
        source.clear()
    result, = snapshot.concept_diagnoses
    hypothesis, = result.hypotheses
    assert isinstance(snapshot.concept_diagnoses, tuple)
    assert isinstance(result.hypotheses, tuple)
    assert result.prerequisite_flags == (PrerequisiteFlag("P3", "unverified"),)
    assert hypothesis.competing_hypothesis_record_ids == ("h2",)
    assert hypothesis.evidence_links == (EvidenceLink("r1", "supporting"), EvidenceLink("r2", "contradicting"))
    with pytest.raises(FrozenInstanceError):
        snapshot.evidence_partition = EvidencePartition.POST_INTERVENTION
    with pytest.raises(FrozenInstanceError):
        hypothesis.evidence_links[0].role = EvidenceRole.CONTEXT
    with pytest.raises(FrozenInstanceError):
        result.prerequisite_flags[0].status = PrerequisiteStatus.FAILED


def test_later_no_gap_snapshot_does_not_replace_baseline_or_assign_an_action():
    baseline = DiagnosticInterpretation("baseline", [ConceptDiagnosis("T2", "insufficient_evidence")])
    later = DiagnosticInterpretation("post_intervention", [ConceptDiagnosis("T2", "no_detected_gap")])
    assert baseline.evidence_partition is EvidencePartition.BASELINE
    assert baseline.concept_diagnoses[0].outcome_status is OutcomeStatus.INSUFFICIENT_EVIDENCE
    assert later.evidence_partition is EvidencePartition.POST_INTERVENTION
    assert later.concept_diagnoses[0].outcome_status is OutcomeStatus.NO_DETECTED_GAP
    assert later.concept_diagnoses[0].next_step is None


@pytest.mark.parametrize("partition", [None, "mixed_baseline_and_post_intervention", ["baseline", "post_intervention"]])
def test_snapshot_requires_one_known_partition(partition):
    with pytest.raises(ValidationError):
        DiagnosticInterpretation(partition, [ConceptDiagnosis("T2", "mixed_evidence")])


@pytest.mark.parametrize("diagnoses", [
    [], ["T2"], [ConceptDiagnosis("T2", "mixed_evidence"), ConceptDiagnosis("T2", "insufficient_evidence")],
])
def test_snapshot_requires_distinct_nonempty_concept_records(diagnoses):
    with pytest.raises(ValidationError):
        DiagnosticInterpretation("baseline", diagnoses)


# Benchmark-shaped illustrations only. No option mapping, scoring or inference.
def test_sdb_mec_01_shaped_abstention_with_unresolved_candidates():
    link = EvidenceLink("r01", "context")
    ids = {"h1": "MEC-T2-001", "h2": "MEC-T1-002", "h3": "MEC-T3-001"}
    candidates = [
        _conceptual(key, mid, [link], competitors=[other for other in ids if other != key])
        for key, mid in ids.items()
    ]
    flags = [PrerequisiteFlag(node, "unverified") for node in ("P3", "P4", "T1")]
    result = ConceptDiagnosis("T2", "insufficient_evidence", candidates, flags)
    assert result.outcome_status is OutcomeStatus.INSUFFICIENT_EVIDENCE
    assert [h.misconception_id for h in result.hypotheses] == list(ids.values())
    assert all(h.status is HypothesisStatus.CANDIDATE and h.evidence_links == (link,) for h in result.hypotheses)
    assert all(flag.status is PrerequisiteStatus.UNVERIFIED for flag in result.prerequisite_flags)


def test_sdb_mec_02_shaped_conflict_references_separate_assessments():
    selection = EvidenceLink("r02", "contradicting", score_id="score-part1-matches-key")
    reasoning = EvidenceLink("r02", "supporting", score_id="score-part2-incompatible")
    concept = _conceptual("inventory", "MEC-T2-002", [selection, reasoning], competitors=["language"])
    language = Hypothesis("language", "reading_language_misunderstanding", "candidate",
                          [EvidenceLink("r02", "context")], competing_hypothesis_record_ids=["inventory"])
    result = ConceptDiagnosis("T2", "mixed_evidence", [concept, language])
    assert result.outcome_status is OutcomeStatus.MIXED_EVIDENCE
    assert result.hypotheses[0].evidence_links == (selection, reasoning)
    assert result.hypotheses[1].error_category is ErrorCategory.READING_LANGUAGE_MISUNDERSTANDING
    assert result.hypotheses[1].competing_hypothesis_record_ids == ("inventory",)


@pytest.mark.parametrize("node, mid, status", [
    ("P2", "MEC-P2-001", HypothesisStatus.WEAKENED), ("T3", "MEC-T3-002", HypothesisStatus.WITHHELD),
])
def test_sdb_mec_03_shaped_arithmetic_alternative(node, mid, status):
    response = f"r03-{node}"
    arithmetic = Hypothesis("math", "mathematical_algebraic_error", "candidate", [EvidenceLink(response, "supporting")])
    concept = _conceptual("concept", mid, [EvidenceLink(response, "contradicting")], status=status, competitors=["math"])
    result = ConceptDiagnosis(node, "insufficient_evidence", [arithmetic, concept])
    assert result.hypotheses[0].error_category is ErrorCategory.MATHEMATICAL_ALGEBRAIC_ERROR
    assert result.hypotheses[0].evidence_links[0].role is EvidenceRole.SUPPORTING
    assert result.hypotheses[1].status is status
    assert result.hypotheses[1].evidence_links[0].role is EvidenceRole.CONTRADICTING


def test_sdb_mec_05_shaped_explicit_prerequisite_and_withheld_target():
    upstream = Hypothesis("upstream", "missing_prerequisite_knowledge", "candidate", [EvidenceLink("r05-p4", "supporting")])
    target = _conceptual("target", "MEC-T2-001", [EvidenceLink("r05-t2", "context")], status="withheld")
    snapshot = DiagnosticInterpretation("baseline", [
        ConceptDiagnosis("P4", "tentative_hypothesis", [upstream]),
        ConceptDiagnosis("T2", "insufficient_evidence", [target], [PrerequisiteFlag("P4", "failed")]),
    ])
    p4, t2 = snapshot.concept_diagnoses
    assert p4.hypotheses[0].error_category is ErrorCategory.MISSING_PREREQUISITE_KNOWLEDGE
    assert t2.outcome_status is OutcomeStatus.INSUFFICIENT_EVIDENCE
    assert t2.prerequisite_flags == (PrerequisiteFlag("P4", "failed"),)
    assert t2.hypotheses[0].status is HypothesisStatus.WITHHELD


def test_same_family_links_do_not_promote_a_candidate():
    links = [EvidenceLink("family-a-variant-1", "supporting"), EvidenceLink("family-a-variant-2", "supporting")]
    candidate = _conceptual("h1", "MEC-T4-001", links)
    result = ConceptDiagnosis("T4", "insufficient_evidence", [candidate])
    assert result.hypotheses[0].evidence_links == tuple(links)
    assert result.hypotheses[0].status is HypothesisStatus.CANDIDATE
    assert result.outcome_status is OutcomeStatus.INSUFFICIENT_EVIDENCE
