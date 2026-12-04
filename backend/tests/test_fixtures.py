"""Self-checks for the shared factories in conftest.py."""

import pytest

from app.domain.diagnosis import diagnose


def test_make_question_defaults_and_overrides(make_question):
    item = make_question(question_id="Q9", misconception_by_option={"A": "MEC-T2-001"})
    assert (item.question_id, item.concept_id) == ("Q9", "T2")
    assert item.misconception_by_option == {"A": "MEC-T2-001"}


def test_make_question_does_not_share_mappings(make_question):
    mapping = {"A": "MEC-T2-001"}
    first, second = make_question(misconception_by_option=mapping), make_question()
    first.misconception_by_option["B"] = "MEC-T2-002"
    assert mapping == {"A": "MEC-T2-001"}
    assert second.misconception_by_option == {}


def test_make_bank_rejects_duplicate_ids(make_question, make_bank):
    with pytest.raises(AssertionError, match="duplicate question_id"):
        make_bank(make_question("Q1"), make_question("Q1"))


def test_factories_feed_diagnose(make_question, make_bank, make_attempts):
    bank = make_bank(
        make_question("Q1", misconception_by_option={"A": "MEC-T2-001"}),
        make_question("Q2", misconception_by_option={"B": "MEC-T2-001"}),
    )
    results = diagnose(make_attempts(("Q1", "A"), ("Q2", "B")), bank)
    assert [(r.concept_id, r.possible_misconception) for r in results] == [("T2", "MEC-T2-001")]


def test_make_attempts_empty(make_attempts):
    assert make_attempts() == []
