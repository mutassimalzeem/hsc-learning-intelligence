"""Provisional Mechanics misconception catalogue tests (#feat/misconception-library)."""

import dataclasses

import pytest

from app.domain.errors import ConflictError, DomainError, NotFoundError, ValidationError
from app.domain.misconceptions import (
    MECHANICS_MISCONCEPTION_CATALOGUE,
    PROVISIONAL_MECHANICS_MISCONCEPTIONS,
    SLICE_CONCEPT_NODE_IDS,
    MisconceptionCatalogue,
    MisconceptionRecord,
    MisconceptionStatus,
)

EXPECTED_SEED_DATA = (
    ("MEC-P1-001", "P1", "Numerical value mistaken for physical quantity"),
    ("MEC-P2-001", "P2", "Magnitude addition ignores direction"),
    ("MEC-P3-001", "P3", "Negative acceleration always means slowing"),
    ("MEC-P4-001", "P4", "Velocity-graph height mistaken for acceleration"),
    ("MEC-T1-001", "T1", "Stationary contact cannot exert force"),
    ("MEC-T1-002", "T1", "Motion arrow invented as an extra force"),
    ("MEC-T2-001", "T2", "Steady motion requires a nonzero resultant"),
    ("MEC-T2-002", "T2", "Zero resultant means no individual forces"),
    ("MEC-T3-001", "T3", "Resultant fixes velocity rather than acceleration"),
    ("MEC-T3-002", "T3", "More mass gives more acceleration for a fixed resultant"),
    ("MEC-T4-001", "T4", "Stronger agent produces the larger paired force"),
    ("MEC-T4-002", "T4", "Interaction pair cancels on one body"),
)


def _make_record(
    misconception_id="MEC-T2-001",
    concept_node_ids=("T2",),
    title="Synthetic misconception title",
    status=MisconceptionStatus.PROVISIONAL,
    merged_into=None,
) -> MisconceptionRecord:
    return MisconceptionRecord(
        misconception_id=misconception_id,
        concept_node_ids=concept_node_ids,
        title=title,
        status=status,
        merged_into=merged_into,
    )


# --- Seeded v1 Mechanics catalogue -----------------------------------------------------------


def test_seeded_catalogue_has_exactly_12_records():
    assert len(PROVISIONAL_MECHANICS_MISCONCEPTIONS) == 12
    assert len(MECHANICS_MISCONCEPTION_CATALOGUE) == 12
    assert len(MECHANICS_MISCONCEPTION_CATALOGUE.records) == 12


def test_seeded_records_match_taxonomy_ids_nodes_and_titles():
    actual = [
        (r.misconception_id, r.concept_node_ids[0], r.title)
        for r in MECHANICS_MISCONCEPTION_CATALOGUE.records
    ]
    assert actual == list(EXPECTED_SEED_DATA)


def test_all_seeded_records_are_provisional_and_unmerged():
    for record in MECHANICS_MISCONCEPTION_CATALOGUE.records:
        assert record.status is MisconceptionStatus.PROVISIONAL
        assert record.merged_into is None


def test_every_seeded_record_has_exactly_one_slice_node():
    for record in MECHANICS_MISCONCEPTION_CATALOGUE.records:
        assert len(record.concept_node_ids) == 1
        assert record.concept_node_ids[0] in SLICE_CONCEPT_NODE_IDS


# --- Immutability ----------------------------------------------------------------------------


def test_catalogue_and_records_are_immutable():
    record = MECHANICS_MISCONCEPTION_CATALOGUE.get("MEC-P1-001")
    with pytest.raises(dataclasses.FrozenInstanceError):
        record.title = "Mutated"
    with pytest.raises(dataclasses.FrozenInstanceError):
        record.status = MisconceptionStatus.TEACHER_REVIEWED
    assert isinstance(record.concept_node_ids, tuple)
    assert isinstance(MECHANICS_MISCONCEPTION_CATALOGUE.records, tuple)

    with pytest.raises(TypeError):
        MECHANICS_MISCONCEPTION_CATALOGUE.by_id["MEC-P1-001"] = record

    with pytest.raises(AttributeError):
        MECHANICS_MISCONCEPTION_CATALOGUE.records = ()


# --- Validation and conflict rules -----------------------------------------------------------


def test_duplicate_id_in_catalogue_raises_conflict_error():
    first = _make_record("MEC-T2-001", ("T2",), "First synthetic title")
    duplicate = _make_record("MEC-T2-001", ("T2",), "Duplicate synthetic title")

    with pytest.raises(ConflictError, match="duplicate misconception_id") as exc_info:
        MisconceptionCatalogue([first, duplicate])

    assert exc_info.value.code == "conflict"
    assert exc_info.value.details[0].field == "misconception_id"


@pytest.mark.parametrize(
    "bad_id",
    ["", "   ", "MEC-T2-1", "MEC-t2-001", "T2-001", "MEC-T2-001 ", "MEC_T2_001", None, 123],
)
def test_malformed_misconception_id_raises_validation_error(bad_id):
    with pytest.raises(ValidationError) as exc_info:
        _make_record(misconception_id=bad_id)

    assert exc_info.value.code == "validation_error"
    assert isinstance(exc_info.value, ValueError)


@pytest.mark.parametrize(
    "bad_nodes",
    [
        (),
        ("T9",),
        ("P5",),
        ("P0",),
        ("ENERGY-1",),
        ("T 2",),
        ("T2", "T2"),
        "T2",
        (123,),
    ],
)
def test_invalid_concept_node_ids_raise_validation_error(bad_nodes):
    with pytest.raises(ValidationError) as exc_info:
        _make_record(concept_node_ids=bad_nodes)

    assert exc_info.value.code == "validation_error"


@pytest.mark.parametrize("bad_title", ["", "   ", None, 42])
def test_blank_or_non_string_title_raises_validation_error(bad_title):
    with pytest.raises(ValidationError) as exc_info:
        _make_record(title=bad_title)

    assert exc_info.value.code == "validation_error"


def test_invalid_status_raises_validation_error():
    with pytest.raises(ValidationError) as exc_info:
        _make_record(status="approved")

    assert exc_info.value.code == "validation_error"


def test_record_supports_plain_string_status_and_list_of_nodes():
    record = _make_record(concept_node_ids=["T1", "T2"], status="provisional")
    assert record.concept_node_ids == ("T1", "T2")
    assert record.status is MisconceptionStatus.PROVISIONAL


# --- Lookups and deterministic order ---------------------------------------------------------


def test_get_returns_exact_record():
    record = MECHANICS_MISCONCEPTION_CATALOGUE.get("MEC-T3-002")
    assert record.misconception_id == "MEC-T3-002"
    assert record.concept_node_ids == ("T3",)
    assert record.title == "More mass gives more acceleration for a fixed resultant"
    assert "MEC-T3-002" in MECHANICS_MISCONCEPTION_CATALOGUE
    assert "MEC-T9-999" not in MECHANICS_MISCONCEPTION_CATALOGUE


@pytest.mark.parametrize("unknown_id", ["MEC-T9-001", "MEC-P1-999", "UNKNOWN"])
def test_unknown_id_lookup_raises_not_found_error(unknown_id):
    with pytest.raises(NotFoundError) as exc_info:
        MECHANICS_MISCONCEPTION_CATALOGUE.get(unknown_id)

    assert exc_info.value.code == "not_found"
    assert isinstance(exc_info.value, DomainError)


@pytest.mark.parametrize("bad_lookup", ["", "   ", None, 42])
def test_blank_or_non_string_lookup_raises_validation_error(bad_lookup):
    with pytest.raises(ValidationError):
        MECHANICS_MISCONCEPTION_CATALOGUE.get(bad_lookup)


def test_for_node_returns_expected_entries_for_all_eight_nodes():
    assert [r.misconception_id for r in MECHANICS_MISCONCEPTION_CATALOGUE.for_node("P1")] == ["MEC-P1-001"]
    assert [r.misconception_id for r in MECHANICS_MISCONCEPTION_CATALOGUE.for_node("P2")] == ["MEC-P2-001"]
    assert [r.misconception_id for r in MECHANICS_MISCONCEPTION_CATALOGUE.for_node("P3")] == ["MEC-P3-001"]
    assert [r.misconception_id for r in MECHANICS_MISCONCEPTION_CATALOGUE.for_node("P4")] == ["MEC-P4-001"]
    assert [r.misconception_id for r in MECHANICS_MISCONCEPTION_CATALOGUE.for_node("T1")] == [
        "MEC-T1-001",
        "MEC-T1-002",
    ]
    assert [r.misconception_id for r in MECHANICS_MISCONCEPTION_CATALOGUE.for_node("T2")] == [
        "MEC-T2-001",
        "MEC-T2-002",
    ]
    assert [r.misconception_id for r in MECHANICS_MISCONCEPTION_CATALOGUE.for_node("T3")] == [
        "MEC-T3-001",
        "MEC-T3-002",
    ]
    assert [r.misconception_id for r in MECHANICS_MISCONCEPTION_CATALOGUE.for_node("T4")] == [
        "MEC-T4-001",
        "MEC-T4-002",
    ]


def test_for_node_returns_empty_tuple_when_valid_node_has_no_entries():
    small_catalogue = MisconceptionCatalogue([_make_record("MEC-P1-001", ("P1",), "Synthetic P1")])
    assert small_catalogue.for_node("T2") == ()


def test_for_unknown_node_raises_not_found_error():
    with pytest.raises(NotFoundError) as exc_info:
        MECHANICS_MISCONCEPTION_CATALOGUE.for_node("T9")

    assert exc_info.value.code == "not_found"


def test_catalogue_exposes_deterministic_order_regardless_of_input_order():
    r3 = _make_record("MEC-T2-002", ("T2",), "Third")
    r1 = _make_record("MEC-P1-001", ("P1",), "First")
    r2 = _make_record("MEC-T2-001", ("T2",), "Second")

    catalogue = MisconceptionCatalogue([r3, r1, r2])
    assert [r.misconception_id for r in catalogue] == ["MEC-P1-001", "MEC-T2-001", "MEC-T2-002"]
    assert [r.misconception_id for r in catalogue.for_node("T2")] == ["MEC-T2-001", "MEC-T2-002"]
    assert list(catalogue.by_id.keys()) == ["MEC-P1-001", "MEC-T2-001", "MEC-T2-002"]


# --- Merged-status consistency ---------------------------------------------------------------


def test_merged_status_requires_valid_merged_into():
    with pytest.raises(ValidationError):
        _make_record("MEC-T2-002", ("T2",), "Merged", status=MisconceptionStatus.MERGED, merged_into=None)

    with pytest.raises(ValidationError):
        _make_record("MEC-T2-002", ("T2",), "Merged", status=MisconceptionStatus.MERGED, merged_into="bad-id")


def test_non_merged_status_rejects_merged_into():
    with pytest.raises(ValidationError):
        _make_record("MEC-T2-002", ("T2",), "Provisional", status=MisconceptionStatus.PROVISIONAL, merged_into="MEC-T2-001")


def test_self_merge_is_rejected():
    with pytest.raises(ConflictError) as exc_info:
        _make_record("MEC-T2-001", ("T2",), "Self merge", status=MisconceptionStatus.MERGED, merged_into="MEC-T2-001")

    assert exc_info.value.code == "conflict"


def test_valid_merged_record_in_catalogue_resolves_to_existing_target():
    target = _make_record("MEC-T2-001", ("T2",), "Target")
    merged = _make_record("MEC-T2-002", ("T2",), "Merged", status=MisconceptionStatus.MERGED, merged_into="MEC-T2-001")

    catalogue = MisconceptionCatalogue([merged, target])
    assert catalogue.get("MEC-T2-002").merged_into == "MEC-T2-001"


def test_merged_record_pointing_to_missing_target_raises_conflict_error():
    orphan = _make_record("MEC-T2-002", ("T2",), "Orphan", status=MisconceptionStatus.MERGED, merged_into="MEC-T2-001")

    with pytest.raises(ConflictError, match="unknown target") as exc_info:
        MisconceptionCatalogue([orphan])

    assert exc_info.value.code == "conflict"


def test_merge_cycle_in_catalogue_raises_conflict_error():
    first = _make_record("MEC-T2-001", ("T2",), "First", status=MisconceptionStatus.MERGED, merged_into="MEC-T2-002")
    second = _make_record("MEC-T2-002", ("T2",), "Second", status=MisconceptionStatus.MERGED, merged_into="MEC-T2-001")

    with pytest.raises(ConflictError, match="cycle") as exc_info:
        MisconceptionCatalogue([first, second])

    assert exc_info.value.code == "conflict"


def test_catalogue_errors_do_not_echo_rejected_inputs_in_messages():
    bad_title = "   "
    with pytest.raises(ValidationError) as exc_info:
        _make_record(title=bad_title)
    assert exc_info.value.details[0].field == "title"

    with pytest.raises(NotFoundError) as not_found_exc:
        MECHANICS_MISCONCEPTION_CATALOGUE.get("MEC-T9-001")
    assert isinstance(not_found_exc.value, DomainError)
    assert not isinstance(not_found_exc.value, ValueError)
