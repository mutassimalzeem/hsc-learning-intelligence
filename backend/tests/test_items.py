"""Question / item domain (#5): options, answer key, rationale, concepts and misconception tags."""

import dataclasses

import pytest

from app.domain.items import (
    CorrectAnswer,
    ErrorCategory,
    OptionRole,
    ResponseFormat,
    check_against_curriculum,
)
from app.domain.misconceptions import MECHANICS_MISCONCEPTION_CATALOGUE

# --- Normal cases ---------------------------------------------------------------------------


def test_valid_single_select_item(make_item):
    item = make_item()
    assert item.response_format is ResponseFormat.SINGLE_SELECT_MCQ
    assert item.options[0].role is OptionRole.CORRECT_ANSWER
    assert item.correct_answer.selected_keys == ("A",)
    assert item.answer_rationale == "Synthetic explanation"


def test_item_links_several_concepts_and_misconception_tags(make_item, make_rationale):
    item = make_item(
        concept_node_ids=["T2", "T3"],
        diagnostic_hypothesis_ids=["MEC-T2-001", "MEC-T2-002", "MEC-T3-001"],
        distractor_rationales=[
            make_rationale("B", misconceptions=["MEC-T2-001", "MEC-T3-001"]),
            make_rationale("C", misconceptions=["MEC-T2-002"]),
        ],
    )
    assert item.concept_node_ids == ("T2", "T3")
    assert item.diagnostic_hypothesis_ids == ("MEC-T2-001", "MEC-T2-002", "MEC-T3-001")
    assert item.distractor_rationales[0].candidate_misconception_ids == ("MEC-T2-001", "MEC-T3-001")


def test_distractor_can_point_to_non_conceptual_causes(make_item, make_rationale):
    rationale = make_rationale("B", misconceptions=[], categories=["unit_conversion_error", "careless_execution"])
    item = make_item(distractor_rationales=[rationale, make_rationale("C")])
    assert item.distractor_rationales[0].candidate_error_categories == (
        ErrorCategory.UNIT_CONVERSION_ERROR, ErrorCategory.CARELESS_EXECUTION
    )


def test_rationale_may_cover_a_response_pattern_as_well_as_options(make_item, make_rationale):
    item = make_item(distractor_rationales=[make_rationale("B"), make_rationale("C"), make_rationale("PATTERN-blank-reason")])
    assert len(item.distractor_rationales) == 3


def test_untagged_item_needs_no_alternative_explanations(make_item, make_rationale):
    no_tags = make_rationale("B", misconceptions=[], categories=["careless_execution"])
    item = make_item(
        diagnostic_hypothesis_ids=[],
        alternative_explanations=[],
        distractor_rationales=[no_tags, dataclasses.replace(no_tags, option_or_pattern_id="C")],
    )
    assert item.diagnostic_hypothesis_ids == ()


def test_multi_select_with_two_correct_keys(make_item, make_option, make_rationale):
    item = make_item(
        response_format="multi_select",
        options=[make_option("A", "correct_answer"), make_option("B", "correct_answer"), make_option("C")],
        correct_answer=CorrectAnswer(["A", "B"]),
        distractor_rationales=[make_rationale("C")],
    )
    assert item.correct_answer.selected_keys == ("A", "B")


def test_mcq_plus_constructed_reason(make_item):
    item = make_item(
        response_format="mcq_plus_constructed_reason",
        requires_constructed_reason=True,
        correct_answer=CorrectAnswer(["A"], "Reason names zero resultant, not zero force."),
    )
    assert item.requires_constructed_reason


def test_short_constructed_response_has_no_options(make_item):
    item = make_item(
        response_format="short_constructed_response",
        options=[],
        correct_answer=CorrectAnswer([], "Synthetic rubric"),
        distractor_rationales=[],
        diagnostic_hypothesis_ids=[],
    )
    assert item.options == ()


def test_items_are_immutable(make_item):
    with pytest.raises(dataclasses.FrozenInstanceError):
        make_item().stem = "changed"


def test_item_matches_curriculum(make_item, make_curriculum):
    check_against_curriculum(make_item(), make_curriculum())  # no error


# --- Identity and required fields --------------------------------------------------------------


@pytest.mark.parametrize("field, value, message", [
    ("item_id", "Q1", "item_id must look like"),
    ("item_id", "ITM-PHY1-T2-0001 ", "item_id"),
    ("item_version", "1.0.0", "item_version must look like"),
    ("item_version", "v1.0", "item_version must look like"),
    ("item_family_id", "T2-HORIZ", "must start with FAM-"),
    ("stem", "   ", "stem is required"),
    ("answer_rationale", "", "answer_rationale is required"),
    ("concept_node_ids", [], "at least one concept_node_id"),
    ("learning_objective_ids", [], "at least one learning_objective_id"),
    ("concept_node_ids", ["T2", "T2"], r"concept_node_ids: duplicate values \['T2'\]"),
    ("diagnostic_hypothesis_ids", ["MEC-T2-001", "T2-misc"], "not MEC-<node>-<nnn> ids"),
    ("diagnostic_hypothesis_ids", ["MEC-T2-001", "MEC-T2-002", "MEC-T2-001"], "diagnostic_hypothesis_ids: duplicate"),
    ("alternative_explanations", [], "need alternative_explanations"),
    ("difficulty", "easy", "difficulty: invalid value 'easy'"),
    ("response_format", "essay", "response_format: invalid value"),
])
def test_invalid_fields_are_rejected(make_item, field, value, message):
    with pytest.raises(ValueError, match=message):
        make_item(**{field: value})


@pytest.mark.parametrize("field, value, message", [
    ("concept_node_ids", "T2", "concept_node_ids: must be a list, got 'T2'"),
    ("diagnostic_hypothesis_ids", "MEC-T2-001", "diagnostic_hypothesis_ids: must be a list"),
    ("requires_constructed_reason", "no", "requires_constructed_reason: expected bool, got str"),
    ("options", [{"key": "A"}, {"key": "B"}], "options: expected Option, got dict"),
    ("correct_answer", {"selected_keys": ["A"]}, "correct_answer: expected CorrectAnswer, got dict"),
    ("stem", None, "stem: expected str, got NoneType"),
])
def test_wrong_types_from_plain_data_are_rejected(make_item, field, value, message):
    with pytest.raises(ValueError, match=message):
        make_item(**{field: value})


def test_placeholder_ids_from_the_benchmark_are_accepted(make_item):
    item = make_item(item_id="ITM-PHY1-T1-PLACEHOLDER-01", item_version="v0.0.0-placeholder")
    assert item.item_version == "v0.0.0-placeholder"


# --- Options and answer key --------------------------------------------------------------------


def test_selected_response_needs_two_options(make_item, make_option):
    with pytest.raises(ValueError, match="needs at least 2 options"):
        make_item(options=[make_option("A", "correct_answer")], distractor_rationales=[])


def test_option_keys_must_be_unique(make_item, make_option):
    with pytest.raises(ValueError, match=r"option keys: duplicate values \['B'\]"):
        make_item(options=[make_option("A", "correct_answer"), make_option("B"), make_option("B")])


def test_key_must_point_at_the_correct_option(make_item):
    with pytest.raises(ValueError, match=r"selected_keys \['B'\] must equal the options marked correct_answer \['A'\]"):
        make_item(correct_answer=CorrectAnswer(["B"]))


def test_key_must_not_be_empty(make_item):
    with pytest.raises(ValueError, match="must equal the options marked correct_answer"):
        make_item(correct_answer=CorrectAnswer([]))


def test_key_to_missing_option_is_rejected(make_item):
    with pytest.raises(ValueError, match="must equal"):
        make_item(correct_answer=CorrectAnswer(["A", "Z"]))


def test_single_select_needs_exactly_one_key(make_item, make_option):
    with pytest.raises(ValueError, match="needs exactly one correct key"):
        make_item(
            options=[make_option("A", "correct_answer"), make_option("B", "correct_answer"), make_option("C")],
            correct_answer=CorrectAnswer(["A", "B"]),
            distractor_rationales=[],
            diagnostic_hypothesis_ids=[],
        )


def test_constructed_format_rejects_options(make_item):
    with pytest.raises(ValueError, match="takes no options or selected keys"):
        make_item(response_format="short_constructed_response", correct_answer=CorrectAnswer(["A"], "rubric"))


def test_constructed_format_needs_rubric(make_item):
    with pytest.raises(ValueError, match="constructed_response_rubric is required"):
        make_item(response_format="short_constructed_response", options=[], correct_answer=CorrectAnswer(),
                  distractor_rationales=[], diagnostic_hypothesis_ids=[])


def test_mcq_plus_reason_must_require_reason(make_item):
    with pytest.raises(ValueError, match="must require a constructed reason"):
        make_item(response_format="mcq_plus_constructed_reason", correct_answer=CorrectAnswer(["A"], "rubric"))


def test_mcq_plus_reason_needs_rubric(make_item):
    with pytest.raises(ValueError, match="constructed_response_rubric is required"):
        make_item(response_format="mcq_plus_constructed_reason", requires_constructed_reason=True)


def test_blank_option_text_is_rejected(make_option):
    with pytest.raises(ValueError, match="key and text are required"):
        make_option("A", text=" ")


# --- Distractor rationales -------------------------------------------------------------------


def test_every_distractor_needs_a_rationale(make_item, make_rationale):
    with pytest.raises(ValueError, match=r"distractors without a rationale \['C'\]"):
        make_item(distractor_rationales=[make_rationale("B")])


def test_rationale_ids_must_be_unique(make_item, make_rationale):
    with pytest.raises(ValueError, match="distractor_rationales: duplicate"):
        make_item(distractor_rationales=[make_rationale("B"), make_rationale("B"), make_rationale("C")])


def test_rationale_misconceptions_must_be_tagged_on_the_item(make_item, make_rationale):
    with pytest.raises(ValueError, match=r"\['MEC-T4-001'\] missing from diagnostic_hypothesis_ids"):
        make_item(distractor_rationales=[make_rationale("B", misconceptions=["MEC-T4-001"]), make_rationale("C")])


def test_rationale_rejects_unknown_error_category(make_rationale):
    with pytest.raises(ValueError, match="'typo'"):
        make_rationale("B", categories=["typo"])


def test_rationale_rejects_malformed_misconception_id(make_rationale):
    with pytest.raises(ValueError, match="not MEC-<node>-<nnn> ids"):
        make_rationale("B", misconceptions=["MEC-T2-1"])


# --- Curriculum cross-checks ------------------------------------------------------------------


def test_unknown_concept_node_is_rejected(make_item, make_curriculum):
    with pytest.raises(ValueError, match=r"unknown concept nodes \['T9'\]"):
        check_against_curriculum(make_item(concept_node_ids=["T2", "T9"]), make_curriculum())


def test_unknown_prerequisite_node_is_rejected(make_item, make_curriculum):
    with pytest.raises(ValueError, match=r"unknown concept nodes \['P9'\]"):
        check_against_curriculum(make_item(prerequisite_node_ids=["P9"]), make_curriculum())


def test_unknown_objective_is_rejected(make_item, make_curriculum):
    with pytest.raises(ValueError, match="unknown learning objective 'LO-T2-99'"):
        check_against_curriculum(make_item(learning_objective_ids=["LO-T2-99"]), make_curriculum())


def test_objective_must_belong_to_an_item_concept(make_item, make_curriculum):
    with pytest.raises(ValueError, match="objective LO-T2-01 belongs to T2, which is not in concept_node_ids"):
        check_against_curriculum(make_item(concept_node_ids=["T1"]), make_curriculum())


# --- Misconception catalogue referential integrity ----------------------------------------------


def test_valid_known_diagnostic_misconception_id(make_item, make_rationale):
    item = make_item(
        diagnostic_hypothesis_ids=("MEC-P1-001",),
        distractor_rationales=[make_rationale("B", misconceptions=()), make_rationale("C", misconceptions=())],
    )
    assert MECHANICS_MISCONCEPTION_CATALOGUE.by_id["MEC-P1-001"].title == "Numerical value mistaken for physical quantity"


def test_valid_known_diagnostic_misconception_ids(make_item, make_rationale):
    item = make_item(
        diagnostic_hypothesis_ids=("MEC-P1-001", "MEC-P2-001"),
        distractor_rationales=[make_rationale("B", misconceptions=()), make_rationale("C", misconceptions=())],
    )
    assert MECHANICS_MISCONCEPTION_CATALOGUE.by_id["MEC-P1-001"].title == "Numerical value mistaken for physical quantity"
    assert MECHANICS_MISCONCEPTION_CATALOGUE.by_id["MEC-P2-001"].title == "Magnitude addition ignores direction"


def test_valid_known_distractor_misconception_id(make_item, make_rationale):
    item = make_item(
        distractor_rationales=[
            make_rationale("B", misconceptions=("MEC-T2-001",)),
            make_rationale("C", misconceptions=()),
        ],
    )
    assert MECHANICS_MISCONCEPTION_CATALOGUE.by_id["MEC-T2-001"].title == "Steady motion requires a nonzero resultant"


def test_unknown_but_correctly_formatted_id_rejected(make_item, make_curriculum, make_rationale):
    with pytest.raises(ValueError, match="misconception IDs not found in catalogue"):
        make_item(
            diagnostic_hypothesis_ids=("MEC-T2-999",),
            distractor_rationales=[make_rationale("B", misconceptions=()), make_rationale("C", misconceptions=())],
        )


def test_malformed_diagnostic_id_rejected(make_item, make_curriculum, make_rationale):
    with pytest.raises(ValueError, match="not MEC-<node>-<nnn> ids"):
        make_item(
            diagnostic_hypothesis_ids=("MEC-T2-1",),
            distractor_rationales=[make_rationale("B", misconceptions=()), make_rationale("C", misconceptions=())],
        )


def test_malformed_distractor_id_rejected(make_item, make_curriculum, make_rationale):
    with pytest.raises(ValueError, match="not MEC-<node>-<nnn> ids"):
        make_item(distractor_rationales=[make_rationale("B", misconceptions=("MEC-T2-1",))])


def test_unknown_distractor_id_rejected(make_item, make_curriculum, make_rationale):
    with pytest.raises(ValueError, match="misconception IDs not found in catalogue"):
        make_item(distractor_rationales=[make_rationale("B", misconceptions=("MEC-T2-999",))])


def test_duplicate_diagnostic_id_rejected(make_item, make_curriculum, make_rationale):
    with pytest.raises(ValueError, match="diagnostic_hypothesis_ids: duplicate"):
        make_item(
            diagnostic_hypothesis_ids=("MEC-T2-001", "MEC-T2-001"),
            distractor_rationales=[make_rationale("B", misconceptions=()), make_rationale("C", misconceptions=())],
        )


def test_duplicate_distractor_misconception_id_rejected(make_item, make_curriculum, make_rationale):
    with pytest.raises(ValueError, match="distractor_rationales: duplicate values"):
        make_item(distractor_rationales=[make_rationale("B", misconceptions=("MEC-T2-001", "MEC-T2-001"))])


def test_all_twelve_seeded_catalogue_ids_resolve(make_item, make_curriculum):
    all_ids = tuple(MECHANICS_MISCONCEPTION_CATALOGUE.records)
    assert len(all_ids) == 12
    for record in all_ids:
        assert MECHANICS_MISCONCEPTION_CATALOGUE.by_id[record.misconception_id] is record


def test_provisional_status_is_accepted(make_item, make_curriculum, make_rationale):
    item = make_item(
        diagnostic_hypothesis_ids=("MEC-T2-001",),
        distractor_rationales=[make_rationale("B", misconceptions=()), make_rationale("C", misconceptions=())],
    )
    assert MECHANICS_MISCONCEPTION_CATALOGUE.get("MEC-T2-001").status.value == "provisional"
    assert item.response_format is ResponseFormat.SINGLE_SELECT_MCQ


def test_no_hardcoded_duplicate_catalogue(make_item):
    referenced_titles = {MECHANICS_MISCONCEPTION_CATALOGUE.by_id[mid].title for mid in ("MEC-T1-001", "MEC-T2-001", "MEC-T3-001", "MEC-T4-001")}
    assert "Steady motion requires a nonzero resultant" in referenced_titles
    assert len(MECHANICS_MISCONCEPTION_CATALOGUE.records) == 12

