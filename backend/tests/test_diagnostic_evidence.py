"""Synthetic raw observations only; no reviewed items or automated judgments."""

from dataclasses import FrozenInstanceError, asdict, dataclass, replace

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
    validate_evidence_against_item,
)
from app.domain.errors import ValidationError
from app.domain.items import CorrectAnswer, ResponseFormat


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


@dataclass(frozen=True)
class _PartialObservation:
    """Test-only grouping: the benchmark gives display text, not a pinned option key."""

    item: ItemProvenance
    exposure: ExposureContext
    displayed_answer: str
    reasoning: ConstructedResponse


P2_REASON = (
    "Because the forces act in opposite directions along the x-axis, I subtract their magnitudes: "
    "(+8 N) + (-3 N) = +4 N, so 4 N rightward."
)
T3_REASON = "Under the same 12 N resultant, doubling mass from 2 kg to 4 kg cuts acceleration in half."
P4_REASON = "The line goes upward, so speed is increasing"
T2_REASON = "Earlier the graph showed it was speeding up, so it needs a forward force."


def _partial(item_id, family, node, stage, displayed_answer, text):
    return _PartialObservation(
        item=ItemProvenance(item_id, "v0.0.0-placeholder", family, "mcq_plus_constructed_reason", [node]),
        exposure=ExposureContext(stage, "none"),
        displayed_answer=displayed_answer,
        reasoning=ConstructedResponse("provided", text),
    )


@pytest.fixture
def sdb_mec_03():
    return (
        _partial(
            "ITM-PHY1-P2-PLACEHOLDER-01", "FAM-P2-COLLINEAR-PLACEHOLDER-A", "P2",
            "initial_diagnostic", "4 N rightward", P2_REASON,
        ),
        _partial(
            "ITM-PHY1-T3-PLACEHOLDER-01", "FAM-T3-MASS-RATIO-PLACEHOLDER-A", "T3",
            "initial_diagnostic", "6 m/s^2 vs 2 m/s^2", T3_REASON,
        ),
    )


@pytest.fixture
def sdb_mec_05():
    return (
        _partial(
            "ITM-PHY1-P4-PLACEHOLDER-01", "FAM-P4-XT-VS-VT-PLACEHOLDER-A", "P4",
            "prerequisite_check", "Velocity is increasing steadily", P4_REASON,
        ),
        _partial(
            "ITM-PHY1-T2-PLACEHOLDER-03", "FAM-T2-GRAPH-LINKED-PLACEHOLDER-B", "T2",
            "initial_diagnostic", "Nonzero rightward net force", T2_REASON,
        ),
    )


def _assert_raw_parts(observation, item_id, family, node, stage, answer, text):
    # Check the complete raw payload: no correctness, error, prerequisite verdict,
    # misconception, diagnosis or mastery annotations belong on these components.
    assert asdict(observation) == {
        "item": {
            "item_id": item_id,
            "item_version": "v0.0.0-placeholder",
            "item_family_id": family,
            "concept_node_ids": (node,),
            "response_format": ResponseFormat.MCQ_PLUS_CONSTRUCTED_REASON,
        },
        "exposure": {
            "assessment_stage": stage,
            "hint_or_repair_exposure": HintOrRepairExposure.NONE,
            "intervention_assignment_id": None,
        },
        "displayed_answer": answer,
        "reasoning": {"state": ConstructedState.PROVIDED, "text": text},
    }


def test_sdb_mec_03_preserves_both_numerical_selections_and_reasons(sdb_mec_03):
    p2, t3 = sdb_mec_03
    _assert_raw_parts(
        p2, "ITM-PHY1-P2-PLACEHOLDER-01", "FAM-P2-COLLINEAR-PLACEHOLDER-A", "P2",
        AssessmentStage.INITIAL_DIAGNOSTIC, "4 N rightward", P2_REASON,
    )
    _assert_raw_parts(
        t3, "ITM-PHY1-T3-PLACEHOLDER-01", "FAM-T3-MASS-RATIO-PLACEHOLDER-A", "T3",
        AssessmentStage.INITIAL_DIAGNOSTIC, "6 m/s^2 vs 2 m/s^2", T3_REASON,
    )


def test_sdb_mec_05_keeps_prerequisite_and_target_separate(sdb_mec_05):
    screener, target = sdb_mec_05
    _assert_raw_parts(
        screener, "ITM-PHY1-P4-PLACEHOLDER-01", "FAM-P4-XT-VS-VT-PLACEHOLDER-A", "P4",
        AssessmentStage.PREREQUISITE_CHECK, "Velocity is increasing steadily", P4_REASON,
    )
    _assert_raw_parts(
        target, "ITM-PHY1-T2-PLACEHOLDER-03", "FAM-T2-GRAPH-LINKED-PLACEHOLDER-B", "T2",
        AssessmentStage.INITIAL_DIAGNOSTIC, "Nonzero rightward net force", T2_REASON,
    )


@pytest.fixture(params=["sdb_mec_03", "sdb_mec_05"])
def partial_case(request):
    return request.getfixturevalue(request.param)


def test_display_only_selections_cannot_complete_an_answered_record(partial_case):
    for observation in partial_case:
        # A missing mapping is not a skip. Never pass the label itself as a key.
        with pytest.raises(ValidationError):
            DiagnosticEvidence(
                item=observation.item,
                exposure=observation.exposure,
                response_state=ResponseState.ANSWERED,
                selected_option_keys=(),
                constructed_response=observation.reasoning,
            )


def test_partial_observations_and_their_components_are_immutable(partial_case):
    for observation in partial_case:
        with pytest.raises(FrozenInstanceError):
            observation.displayed_answer = "changed"
        with pytest.raises(FrozenInstanceError):
            observation.item.concept_node_ids = ()
        with pytest.raises(FrozenInstanceError):
            observation.exposure.hint_or_repair_exposure = HintOrRepairExposure.HINT_SHOWN
        with pytest.raises(FrozenInstanceError):
            observation.reasoning.text = "changed"


def test_replacing_reasoning_preserves_a_known_selection(sdb_mec_02):
    # Exercise the real keyed contract only where the benchmark supplies a key.
    changed = replace(sdb_mec_02, constructed_response=ConstructedResponse("blank"))
    assert changed.selected_option_keys == sdb_mec_02.selected_option_keys == ("A",)
    assert changed.constructed_response.state is ConstructedState.BLANK
    assert sdb_mec_02.constructed_response.text == ROPE_REASON


# Pinned validation uses test-authored items, never benchmark placeholder mappings.
def _evidence_for(item, keys=(), *, reason=None, state=ResponseState.ANSWERED):
    return DiagnosticEvidence(
        item=ItemProvenance.from_item(item),
        exposure=ExposureContext("initial_diagnostic", "none"),
        response_state=state,
        selected_option_keys=keys,
        constructed_response=reason,
    )


@pytest.mark.parametrize("key", ["A", "B"])
def test_pinned_validation_accepts_both_keyed_answer_and_distractor(make_item, key):
    item = make_item(concept_node_ids=("T2", "T3"))
    evidence = _evidence_for(item, (key,))
    assert validate_evidence_against_item(evidence, item) is None


def test_pinned_validation_accepts_multiple_distinct_selections(make_item):
    item = make_item(response_format="multi_select")
    evidence = _evidence_for(item, ("C", "A"))
    assert validate_evidence_against_item(evidence, item) is None
    assert evidence.selected_option_keys == ("C", "A")


def test_pinned_validation_accepts_constructed_only_without_keys(make_item):
    item = make_item(
        response_format="short_constructed_response", options=(), distractor_rationales=(),
        diagnostic_hypothesis_ids=(), correct_answer=CorrectAnswer((), "Synthetic rubric"),
    )
    evidence = _evidence_for(item, reason=ConstructedResponse("provided", "  Synthetic text.\n"))
    assert validate_evidence_against_item(evidence, item) is None
    assert evidence.constructed_response.text == "  Synthetic text.\n"


@pytest.mark.parametrize("state", [ResponseState.SKIPPED, ResponseState.TIMED_OUT])
def test_pinned_validation_checks_provenance_even_without_a_selection(make_item, state):
    item = make_item()
    evidence = _evidence_for(item, state=state)
    assert validate_evidence_against_item(evidence, item) is None
    with pytest.raises(ValidationError):
        validate_evidence_against_item(evidence, replace(item, item_version="v2.0.0"))


@pytest.mark.parametrize("field, value", [
    ("item_id", "ITM-PHY1-T2-0002"),
    ("item_version", "v0.1.0-other"),
    ("item_family_id", "FAM-T2-OTHER"),
    ("response_format", ResponseFormat.MULTI_SELECT),
    ("concept_node_ids", ("T2",)),
    ("concept_node_ids", ("T3", "T2")),
])
def test_existing_key_does_not_excuse_mismatched_provenance(make_item, field, value):
    item = make_item(concept_node_ids=("T2", "T3"))
    evidence = _evidence_for(item, ("B",))
    mismatch = replace(evidence.item, **{field: value})
    with pytest.raises(ValidationError) as exc:
        validate_evidence_against_item(replace(evidence, item=mismatch), item)
    assert exc.value.details[0].field == "item"


@pytest.mark.parametrize("keys", [("A", "A"), ("A", "unknown")])
def test_pinned_validation_checks_every_key_and_rejects_duplicates(make_item, keys):
    item = make_item(response_format="multi_select")
    evidence = _evidence_for(item, keys)
    with pytest.raises(ValidationError) as exc:
        validate_evidence_against_item(evidence, item)
    assert exc.value.details[0].field == "selected_option_keys"


@pytest.mark.parametrize("change", [{"item_id": "ITM-PHY1-T2-0002"}, {"item_version": "v2.0.0"}])
def test_option_key_does_not_transfer_between_items_or_versions(make_item, make_option, make_rationale, change):
    pinned = make_item()
    other = replace(
        pinned, **change,
        options=(*pinned.options, make_option("D")),
        distractor_rationales=(*pinned.distractor_rationales, make_rationale("D")),
    )
    validate_evidence_against_item(_evidence_for(other, ("D",)), other)
    with pytest.raises(ValidationError):
        validate_evidence_against_item(_evidence_for(pinned, ("D",)), pinned)


def test_display_text_is_not_an_option_key(make_item):
    item = make_item()
    evidence = _evidence_for(item, (item.options[0].text,))
    with pytest.raises(ValidationError):
        validate_evidence_against_item(evidence, item)


@pytest.mark.parametrize("key", ["B", "unrecognized-selection"])
def test_pinned_validation_preserves_inputs_and_keeps_errors_private(make_item, key):
    item = make_item(
        response_format="mcq_plus_constructed_reason", requires_constructed_reason=True,
        correct_answer=CorrectAnswer(("A",), "Synthetic rubric"),
    )
    text = "  Synthetic private reasoning.\n"
    evidence = _evidence_for(item, (key,), reason=ConstructedResponse("provided", text))
    before = asdict(item), asdict(evidence)
    if key == "B":
        assert validate_evidence_against_item(evidence, item) is None
    else:
        with pytest.raises(ValidationError) as exc:
            validate_evidence_against_item(evidence, item)
        for output in (str(exc.value), repr(exc.value), str(exc.value.to_dict())):
            assert text.strip() not in output
            assert key not in output
    assert (asdict(item), asdict(evidence)) == before