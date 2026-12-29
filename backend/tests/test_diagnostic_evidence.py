"""Synthetic raw observations only; no reviewed items or automated judgments."""

from dataclasses import FrozenInstanceError, replace

import pytest

from app.domain.diagnostic_evidence import (
    AssessmentStage,
    ConstructedResponse,
    ConstructedState,
    DiagnosticEvidence,
    ExposureContext,
    HintOrRepairExposure,
    ItemProvenance,
    ResponseState,
)
from app.domain.errors import ValidationError
from app.domain.items import ResponseFormat


@pytest.fixture
def sdb_mec_01():
    return DiagnosticEvidence(
        item=ItemProvenance(
            item_id="ITM-PHY1-T2-PLACEHOLDER-01",
            item_version="v0.0.0-placeholder",
            item_family_id="FAM-T2-MOTION-PLACEHOLDER-A",
            response_format="single_select_mcq",
            concept_node_ids=["T2"],
        ),
        exposure=ExposureContext("initial_diagnostic", "none"),
        response_state="answered",
        selected_option_keys=["B"],
    )


ROPE_REASON = "The two rope pulls cancel out completely, so there are no individual forces acting on the cart."


@pytest.fixture
def sdb_mec_02():
    return DiagnosticEvidence(
        item=ItemProvenance(
            item_id="ITM-PHY1-T2-PLACEHOLDER-02",
            item_version="v0.0.0-placeholder",
            item_family_id="FAM-T2-INVENTORY-PLACEHOLDER-A",
            response_format="mcq_plus_constructed_reason",
            concept_node_ids=("T2",),
        ),
        exposure=ExposureContext("initial_diagnostic", "none"),
        response_state="answered",
        selected_option_keys=("A",),
        constructed_response=ConstructedResponse("provided", ROPE_REASON),
    )


def test_sdb_mec_01_baseline_selection_without_reasoning(sdb_mec_01):
    observation = sdb_mec_01
    assert observation.item.item_id == "ITM-PHY1-T2-PLACEHOLDER-01"
    assert observation.item.item_version == "v0.0.0-placeholder"
    assert observation.item.item_family_id == "FAM-T2-MOTION-PLACEHOLDER-A"
    assert observation.item.concept_node_ids == ("T2",)
    assert observation.item.response_format is ResponseFormat.SINGLE_SELECT_MCQ
    assert observation.exposure.assessment_stage is AssessmentStage.INITIAL_DIAGNOSTIC
    assert observation.exposure.hint_or_repair_exposure is HintOrRepairExposure.NONE
    assert observation.response_state is ResponseState.ANSWERED
    assert observation.selected_option_keys == ("B",)
    assert observation.constructed_response is None
    assert not observation.self_reported_uncertainty


def test_sdb_mec_02_parts_share_provenance_not_judgments(sdb_mec_02):
    # Benchmark expectation only: correct option, incompatible_or_contradictory reasoning.
    observation = sdb_mec_02
    assert observation.item.item_id == "ITM-PHY1-T2-PLACEHOLDER-02"
    assert observation.item.item_version == "v0.0.0-placeholder"
    assert observation.item.item_family_id == "FAM-T2-INVENTORY-PLACEHOLDER-A"
    assert observation.item.concept_node_ids == ("T2",)
    assert observation.item.response_format is ResponseFormat.MCQ_PLUS_CONSTRUCTED_REASON
    assert observation.exposure == ExposureContext(AssessmentStage.INITIAL_DIAGNOSTIC, HintOrRepairExposure.NONE)
    assert observation.selected_option_keys == ("A",)
    assert observation.constructed_response.state is ConstructedState.PROVIDED
    assert observation.constructed_response.text == ROPE_REASON
    assert replace(observation, selected_option_keys=["B"]).constructed_response == observation.constructed_response


def test_blank_and_missing_reasons_preserve_part_one(sdb_mec_02):
    blank = replace(sdb_mec_02, constructed_response=ConstructedResponse("blank", "  "))
    missing = replace(sdb_mec_02, constructed_response=ConstructedResponse("missing"))
    assert blank.selected_option_keys == missing.selected_option_keys == ("A",)
    assert blank.constructed_response.state is ConstructedState.BLANK
    assert blank.constructed_response.text == "  "
    assert missing.constructed_response.state is ConstructedState.MISSING
    assert missing.constructed_response.text is None


@pytest.mark.parametrize("state", [ResponseState.SKIPPED, ResponseState.TIMED_OUT])
def test_non_answers_keep_their_state_and_no_selection(sdb_mec_01, state):
    response = replace(sdb_mec_01, response_state=state.value, selected_option_keys=[])
    assert response.response_state is state
    assert response.selected_option_keys == ()
    assert not response.self_reported_uncertainty


def test_uncertainty_is_an_explicit_report_not_an_inference(sdb_mec_02):
    reported = replace(sdb_mec_02, self_reported_uncertainty=True)
    assert reported.self_reported_uncertainty and not sdb_mec_02.self_reported_uncertainty
    assert reported.selected_option_keys == sdb_mec_02.selected_option_keys
    assert reported.constructed_response == sdb_mec_02.constructed_response


@pytest.mark.parametrize("stage, exposure", [
    ("guided_repair", "hint_shown"),
    ("guided_repair", "worked_example_shown"),
    ("uncued_transfer", "none"),
    ("delayed_reassessment", "repair_completed"),
])
def test_later_observation_does_not_rewrite_baseline(sdb_mec_01, stage, exposure):
    later = replace(sdb_mec_01, exposure=ExposureContext(stage, exposure, "synthetic-assignment"))
    assert later.exposure.assessment_stage is AssessmentStage(stage)
    assert later.exposure.hint_or_repair_exposure is HintOrRepairExposure(exposure)
    assert later.exposure.intervention_assignment_id == "synthetic-assignment"
    assert sdb_mec_01.exposure == ExposureContext("initial_diagnostic", "none")


def test_item_projection_keeps_exact_version_and_family(make_item):
    item = make_item(concept_node_ids=["T2", "T3"])
    provenance = ItemProvenance.from_item(item)
    assert provenance.item_version == item.item_version
    assert provenance.item_family_id == item.item_family_id
    assert provenance.concept_node_ids == ("T2", "T3")


def test_evidence_and_parts_are_frozen(sdb_mec_02):
    with pytest.raises(FrozenInstanceError):
        sdb_mec_02.selected_option_keys = ()
    with pytest.raises(FrozenInstanceError):
        sdb_mec_02.item.item_version = "v2.0.0"
    with pytest.raises(FrozenInstanceError):
        sdb_mec_02.constructed_response.text = "changed"
    with pytest.raises(FrozenInstanceError):
        sdb_mec_02.exposure.assessment_stage = AssessmentStage.GUIDED_REPAIR


def test_mutable_inputs_are_snapshotted(sdb_mec_01):
    nodes, keys = ["T2"], ["B"]
    evidence = replace(sdb_mec_01, item=replace(sdb_mec_01.item, concept_node_ids=nodes), selected_option_keys=keys)
    nodes.clear()
    keys.append("C")
    assert evidence.item.concept_node_ids == ("T2",)
    assert evidence.selected_option_keys == ("B",)


@pytest.mark.parametrize("name, value", [
    ("item_id", "Q1"), ("item_id", ""), ("item_version", "latest"), ("item_version", None),
    ("item_family_id", "T2"), ("item_family_id", "FAM-"), ("item_family_id", "FAM-T2 X"),
    ("concept_node_ids", []), ("concept_node_ids", ["T2", "T2"]), ("concept_node_ids", ["T9"]),
    ("concept_node_ids", "T2"), ("concept_node_ids", {"T2": 1}), ("response_format", "unknown"),
])
def test_invalid_provenance_rejected(sdb_mec_01, name, value):
    with pytest.raises(ValidationError):
        replace(sdb_mec_01.item, **{name: value})


@pytest.mark.parametrize("changes", [
    {"response_state": "skipped"}, {"response_state": "timed_out"}, {"response_state": "incorrect"},
    {"response_state": "skipped", "selected_option_keys": ()}, {"selected_option_keys": []},
    {"selected_option_keys": ["A", "B"]}, {"selected_option_keys": [" "]}, {"selected_option_keys": "A"},
    {"constructed_response": None}, {"self_reported_uncertainty": "yes"},
])
def test_inconsistent_or_malformed_responses_rejected(sdb_mec_02, changes):
    with pytest.raises(ValidationError):
        replace(sdb_mec_02, **changes)


@pytest.mark.parametrize("state, text", [
    ("provided", None), ("provided", "  "), ("blank", ROPE_REASON), ("missing", ""),
    ("missing", ROPE_REASON), ("contradictory", ROPE_REASON), ("irrelevant", ROPE_REASON),
])
def test_reasoning_rejects_judgments_and_inconsistent_text_without_echoing_it(state, text):
    with pytest.raises(ValidationError) as exc:
        ConstructedResponse(state, text)
    assert ROPE_REASON not in str(exc.value.to_dict())


def test_reasoning_preserved_verbatim_but_not_in_repr(sdb_mec_02):
    text = f"  {ROPE_REASON}\n"
    observation = replace(sdb_mec_02, constructed_response=ConstructedResponse("provided", text))
    assert observation.constructed_response.text == text
    assert ROPE_REASON not in repr(observation)


def test_transfer_requires_repair_linkage():
    with pytest.raises(ValidationError):
        ExposureContext("uncued_transfer", "none")


def test_multiple_selections_are_not_restricted_to_a_single_key(sdb_mec_01):
    item = replace(sdb_mec_01.item, response_format="multi_select")
    response = replace(sdb_mec_01, item=item, selected_option_keys=["A", "C"])
    assert response.selected_option_keys == ("A", "C")
    with pytest.raises(ValidationError):
        replace(response, selected_option_keys=[])


def test_constructed_only_observation_needs_no_selection(sdb_mec_02):
    item = replace(sdb_mec_02.item, response_format="short_constructed_response")
    response = replace(sdb_mec_02, item=item, selected_option_keys=[])
    assert response.constructed_response.text == ROPE_REASON
    with pytest.raises(ValidationError):
        replace(response, constructed_response=None)
    with pytest.raises(ValidationError):
        replace(response, selected_option_keys=["A"])