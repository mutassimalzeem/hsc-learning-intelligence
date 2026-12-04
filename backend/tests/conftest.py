"""Shared pytest fixtures for backend domain tests.

Synthetic data only (RULES.md #9). Database fixtures are intentionally absent until
feat/database-infrastructure provides the engine, session factory and test DB settings.
"""

import pytest

from app.domain.curriculum import (
    Chapter,
    ConceptNode,
    Curriculum,
    CurriculumVersion,
    LearningObjective,
    NodeRole,
    OfficialAnchor,
    Paper,
    PrerequisiteEdge,
    Subject,
    Topic,
)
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


# --- Curriculum (#4) -------------------------------------------------------------------------

ANCHOR_CH4 = OfficialAnchor(source_ref="S2", chapter_number=4, outcome_numbers=(3, 4), viewer_page=32)


@pytest.fixture
def make_node():
    """Factory for ConceptNode; role follows the P*/T* slice convention unless given."""

    def _make(concept_node_id="T2", topic_id="PHY1-CH04-TP01", node_role=None, **overrides):
        role = node_role or (NodeRole.PREREQUISITE_CHECK if concept_node_id.startswith("P") else NodeRole.DIAGNOSTIC_TARGET)
        values = dict(
            concept_node_id=concept_node_id,
            label=f"Synthetic node {concept_node_id}",
            node_role=role,
            topic_id=topic_id,
            learning_focus="Synthetic learning focus",
            official_anchor=ANCHOR_CH4,
        )
        return ConceptNode(**{**values, **overrides})

    return _make


@pytest.fixture
def make_edge():
    def _make(from_node_id, to_node_id, rationale="Synthetic rationale", **overrides):
        return PrerequisiteEdge(from_node_id, to_node_id, rationale, **overrides)

    return _make


@pytest.fixture
def make_curriculum(make_node, make_edge):
    """Build a small valid Curriculum (P2 -> T1 -> T2); pass any constructor argument to override it.

    Synthetic mini-slice for tests, not the seed data (that is #7).
    """

    def _make(**overrides):
        parts = dict(
            version=CurriculumVersion(
                curriculum_version_id="CURV-NCTB-2012-PHY",
                authority="NCTB",
                title="Synthetic curriculum title",
                source_ref="S2",
                version_label="2012",
                applicability_notes="Unresolved",
            ),
            subjects=[Subject("PHY", "Physics", "CURV-NCTB-2012-PHY", order=1)],
            papers=[Paper("PHY1", "Physics 1st Paper", "PHY", order=1)],
            chapters=[
                Chapter("PHY1-CH02", "Vectors", "PHY1", order=2, chapter_number=2),
                Chapter("PHY1-CH04", "Newtonian mechanics", "PHY1", order=4, chapter_number=4),
            ],
            topics=[
                Topic("PHY1-CH02-TP01", "Directed quantities", "PHY1-CH02", order=1),
                Topic("PHY1-CH04-TP01", "Force and motion", "PHY1-CH04", order=1),
            ],
            concept_nodes=[
                make_node("P2", topic_id="PHY1-CH02-TP01"),
                make_node("T1"),
                make_node("T2"),
            ],
            edges=[make_edge("P2", "T1"), make_edge("T1", "T2")],
            objectives=[
                LearningObjective("LO-T2-01", "T2", "Synthetic objective", is_placeholder=True, official_anchor=ANCHOR_CH4)
            ],
        )
        return Curriculum(**{**parts, **overrides})

    return _make
