"""Shared pytest fixtures for backend domain tests.

Synthetic data only (RULES.md #9). Database fixtures are intentionally absent until
feat/database-infrastructure provides the engine, session factory and test DB settings.
"""

import pytest

from app.domain.diagnosis import QuestionItem, StudentAttempt


@pytest.fixture
def make_question():
    """Factory for QuestionItem with synthetic defaults; override only what a test cares about."""

    def _make(question_id="Q1", concept_id="T2", misconception_by_option=None):
        # Copy so tests never share one mapping between items.
        return QuestionItem(question_id, concept_id, dict(misconception_by_option or {}))

    return _make


@pytest.fixture
def make_bank():
    """Build the {question_id: QuestionItem} bank that diagnose() expects."""

    def _make(*items):
        bank = {item.question_id: item for item in items}
        assert len(bank) == len(items), "duplicate question_id in bank"
        return bank

    return _make


@pytest.fixture
def make_attempts():
    """Build StudentAttempts from (question_id, option) pairs: make_attempts(("Q1", "A"), ("Q2", "B"))."""

    def _make(*pairs):
        return [StudentAttempt(question_id, option) for question_id, option in pairs]

    return _make
