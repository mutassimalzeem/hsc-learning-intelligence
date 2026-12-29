"""Synthetic, externally supplied judgments; not engine results or reviewed labels."""

from dataclasses import FrozenInstanceError, asdict, replace

import pytest

from app.domain.diagnostic_assessment import (
    AssessmentSource,
    AssessmentStatus,
    DiagnosticAssessment,
    ReasoningAssessment,
    SelectionAssessment,
    validate_assessment_against_evidence,
)
from app.domain.diagnostic_evidence import (
    ConstructedResponse,
    DiagnosticEvidence,
    ExposureContext,
    IdentifiedDiagnosticEvidence,
    ItemProvenance,
)
from app.domain.errors import ValidationError
from app.domain.items import CorrectAnswer


@pytest.fixture
def unassessed():
    return DiagnosticAssessment(
        response_id="synthetic-response",
        item_id="ITM-PHY1-T2-0001",
        item_version="v0.1.0-draft",
        selected_response_outcome="not_assessed",
        reasoning_assessment="not_assessed",
        status="not_assessed",
    )


def test_unassessed_is_neither_wrong_nor_unclear(unassessed):
    assert unassessed.status is AssessmentStatus.NOT_ASSESSED
    assert unassessed.selected_response_outcome is SelectionAssessment.NOT_ASSESSED
    assert unassessed.selected_response_outcome is not SelectionAssessment.DOES_NOT_MATCH_KEY
    assert unassessed.reasoning_assessment is ReasoningAssessment.NOT_ASSESSED
    assert unassessed.reasoning_assessment not in (ReasoningAssessment.CONTRADICTORY, ReasoningAssessment.UNCLEAR)
    assert unassessed.scored_by is None


@pytest.mark.parametrize("selection", list(SelectionAssessment))
def test_selection_does_not_assess_reasoning(unassessed, selection):
    assessment = replace(unassessed, selected_response_outcome=selection.value, status="pending_review")
    assert assessment.selected_response_outcome is selection
    assert assessment.reasoning_assessment is ReasoningAssessment.NOT_ASSESSED
    assert assessment.status is AssessmentStatus.PENDING_REVIEW


@pytest.mark.parametrize("reasoning", list(ReasoningAssessment))
def test_reasoning_does_not_assign_a_selection(unassessed, reasoning):
    assessment = replace(unassessed, selected_response_outcome="not_applicable", reasoning_assessment=reasoning.value)
    assert assessment.reasoning_assessment is reasoning
    assert assessment.selected_response_outcome is SelectionAssessment.NOT_APPLICABLE


def test_unclear_is_not_scientific_incompatibility(unassessed):
    assessment = replace(unassessed, reasoning_assessment="unclear", status="assessed")
    assert assessment.reasoning_assessment is ReasoningAssessment.UNCLEAR
    assert assessment.reasoning_assessment is not ReasoningAssessment.CONTRADICTORY


@pytest.mark.parametrize("source", [AssessmentSource.RULE, AssessmentSource.TEACHER])
def test_synthetic_source_is_metadata_not_approval(unassessed, source):
    assessment = replace(unassessed, scored_by=source.value, status="pending_review")
    assert assessment.scored_by is source
    assert assessment.status is AssessmentStatus.PENDING_REVIEW


@pytest.mark.parametrize("name, value", [
    ("response_id", ""), ("response_id", "  "), ("response_id", "r 1"), ("response_id", []),
    ("item_id", ""), ("item_id", "Q1"), ("item_id", "ITM-PHY1-T2-0001\n"), ("item_id", None),
    ("item_version", " "), ("item_version", "latest"), ("item_version", "v1.0"), ("item_version", 1),
    ("selected_response_outcome", "wrong"), ("selected_response_outcome", ["matches_key"]),
    ("reasoning_assessment", "matches_key"), ("reasoning_assessment", {}),
    ("status", "approved"), ("status", None), ("scored_by", "llm"), ("scored_by", []),
])
def test_malformed_values_are_rejected_at_their_field(unassessed, name, value):
    with pytest.raises(ValidationError) as exc:
        replace(unassessed, **{name: value})
    assert exc.value.details[0].field == name


@pytest.mark.parametrize("name", [
    "response_id", "item_id", "item_version", "selected_response_outcome", "reasoning_assessment", "status", "scored_by",
])
def test_invalid_inputs_do_not_leak_into_errors(unassessed, name):
    text = "Synthetic private reasoning."
    with pytest.raises(ValidationError) as exc:
        replace(unassessed, **{name: text})
    for output in (str(exc.value), repr(exc.value), str(exc.value.to_dict())):
        assert text not in output


def test_assessment_cannot_be_rewritten(unassessed):
    with pytest.raises(FrozenInstanceError):
        unassessed.status = AssessmentStatus.ASSESSED
    with pytest.raises(FrozenInstanceError):
        unassessed.item_version = "v2.0.0"


def test_sdb_mec_02_shaped_conflict_contains_only_references_and_judgments():
    assessment = DiagnosticAssessment(
        response_id="synthetic-02",
        item_id="ITM-PHY1-T2-PLACEHOLDER-02",
        item_version="v0.0.0-placeholder",
        selected_response_outcome="matches_key",
        reasoning_assessment="contradictory",
        status="assessed",
    )
    # No raw text, generated explanation, hypothesis or diagnostic outcome.
    assert asdict(assessment) == {
        "response_id": "synthetic-02",
        "item_id": "ITM-PHY1-T2-PLACEHOLDER-02",
        "item_version": "v0.0.0-placeholder",
        "selected_response_outcome": SelectionAssessment.MATCHES_KEY,
        "reasoning_assessment": ReasoningAssessment.CONTRADICTORY,
        "status": AssessmentStatus.ASSESSED,
        "scored_by": None,
    }


@pytest.mark.parametrize("node", ["P2", "T3"])
def test_sdb_mec_03_shaped_arithmetic_alternative_without_option_mappings(node):
    # Illustrative judgments only. Neither the option key nor the cause is inferred.
    assessment = DiagnosticAssessment(
        response_id=f"synthetic-03-{node}",
        item_id=f"ITM-PHY1-{node}-PLACEHOLDER-01",
        item_version="v0.0.0-placeholder",
        selected_response_outcome=SelectionAssessment.DOES_NOT_MATCH_KEY,
        reasoning_assessment=ReasoningAssessment.COMPATIBLE,
        status=AssessmentStatus.ASSESSED,
    )
    assert assessment.selected_response_outcome is SelectionAssessment.DOES_NOT_MATCH_KEY
    assert assessment.reasoning_assessment is ReasoningAssessment.COMPATIBLE
    assert assessment.scored_by is None


@pytest.fixture
def pinned_response(make_item, unassessed):
    item = make_item(
        response_format="mcq_plus_constructed_reason", requires_constructed_reason=True,
        correct_answer=CorrectAnswer(("A",), "Synthetic rubric"),
    )
    raw = DiagnosticEvidence(
        item=ItemProvenance.from_item(item),
        exposure=ExposureContext("initial_diagnostic", "none"),
        response_state="answered",
        selected_option_keys=("B",),
        constructed_response=ConstructedResponse("provided", "Synthetic private reasoning."),
    )
    return unassessed, IdentifiedDiagnosticEvidence(unassessed.response_id, raw), item


@pytest.mark.parametrize("response_id", ["", "   ", "r 1", "r1\n", None, []])
def test_identified_evidence_rejects_malformed_references(pinned_response, response_id):
    _, identified, _ = pinned_response
    with pytest.raises(ValidationError) as exc:
        IdentifiedDiagnosticEvidence(response_id, identified.evidence)
    assert exc.value.details[0].field == "response_id"


def test_identified_evidence_requires_an_immutable_observation():
    with pytest.raises(ValidationError) as exc:
        IdentifiedDiagnosticEvidence("r1", {})
    assert exc.value.details[0].field == "evidence"


def test_wrapper_and_observation_are_frozen(pinned_response):
    _, identified, _ = pinned_response
    with pytest.raises(FrozenInstanceError):
        identified.response_id = "other"
    with pytest.raises(FrozenInstanceError):
        identified.evidence = None
    with pytest.raises(FrozenInstanceError):
        identified.evidence.selected_option_keys = ("A",)


def test_validation_preserves_inputs_without_rechecking_judgments(pinned_response):
    assessment, identified, item = pinned_response
    # Deliberately disagree with the synthetic key: only the references matter here.
    supplied = replace(assessment, selected_response_outcome="matches_key",
                       reasoning_assessment="contradictory", status="assessed")
    before = asdict(supplied), asdict(identified), asdict(item)
    assert validate_assessment_against_evidence(supplied, identified, item) is None
    assert (asdict(supplied), asdict(identified), asdict(item)) == before


def test_identical_observations_on_one_version_are_not_interchangeable(pinned_response):
    first, original, item = pinned_response
    second = replace(first, response_id="private-second-response")
    retry = replace(original, response_id=second.response_id)
    validate_assessment_against_evidence(first, original, item)
    validate_assessment_against_evidence(second, retry, item)
    with pytest.raises(ValidationError) as exc:
        validate_assessment_against_evidence(first, retry, item)
    assert exc.value.details[0].field == "response_id"
    assert second.response_id not in repr(exc.value)


@pytest.mark.parametrize("field, value", [
    ("response_id", "private-response"),
    ("item_id", "ITM-PHY1-T2-PRIVATE"),
    ("item_version", "v2.0.0-private"),
])
def test_assessment_reference_errors_are_specific_and_safe(pinned_response, field, value):
    assessment, identified, item = pinned_response
    mismatch = replace(assessment, **{field: value})
    before = asdict(mismatch), asdict(identified), asdict(item)
    with pytest.raises(ValidationError) as exc:
        validate_assessment_against_evidence(mismatch, identified, item)
    assert exc.value.details[0].field == field
    for output in (str(exc.value), repr(exc.value), str(exc.value.to_dict())):
        assert value not in output
        assert identified.response_id not in output
        assert identified.evidence.constructed_response.text not in output
    assert (asdict(mismatch), asdict(identified), asdict(item)) == before


@pytest.mark.parametrize("change", [{"item_version": "v2.0.0"}, {"item_family_id": "FAM-T2-OTHER"}])
def test_matching_assessment_cannot_mask_other_evidence_provenance(pinned_response, change):
    assessment, identified, item = pinned_response
    other = replace(identified.evidence.item, **change)
    raw = replace(identified.evidence, item=other)
    with pytest.raises(ValidationError) as exc:
        validate_assessment_against_evidence(assessment, replace(identified, evidence=raw), item)
    assert exc.value.details[0].field == "item"
    assert exc.value.details[0].issue == "provenance_mismatch"


def test_wrapped_evidence_still_requires_pinned_option_membership(pinned_response):
    assessment, identified, item = pinned_response
    raw = replace(identified.evidence, selected_option_keys=("private-selection",))
    with pytest.raises(ValidationError) as exc:
        validate_assessment_against_evidence(assessment, replace(identified, evidence=raw), item)
    assert exc.value.details[0].field == "selected_option_keys"
    assert "private-selection" not in repr(exc.value)
    assert raw.constructed_response.text not in repr(exc.value)
