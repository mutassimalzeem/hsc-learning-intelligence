"""Curriculum domain (#4): hierarchy, prerequisite graph and record validation."""

import dataclasses

import pytest

from app.domain.curriculum import (
    LearningObjective,
    NodeRole,
    OfficialAnchor,
    PrerequisiteEdge,
    ReviewStatus,
    Subject,
    Topic,
)


# --- Normal cases ---------------------------------------------------------------------------


def test_valid_curriculum_builds_and_answers_queries(make_curriculum):
    c = make_curriculum()
    assert c.direct_prerequisites("T2") == ("T1",)
    assert c.all_prerequisites("T2") == ("P2", "T1")
    assert c.dependents("P2") == ("T1",)
    assert c.teaching_order() == ("P2", "T1", "T2")
    assert [o.learning_objective_id for o in c.objectives_for("T2")] == ["LO-T2-01"]
    assert c.objectives_for("T1") == ()


def test_concept_belongs_to_one_hierarchy(make_curriculum):
    topic, chapter, paper, subject = make_curriculum().lineage("T2")
    assert (topic.topic_id, chapter.chapter_number, paper.paper_id, subject.subject_id) == (
        "PHY1-CH04-TP01", 4, "PHY1", "PHY"
    )


def test_node_with_several_prerequisites(make_curriculum, make_node, make_edge):
    # T2's research prerequisites are P3, P4 and T1; P4 itself depends on P3.
    c = make_curriculum(
        concept_nodes=[make_node(n) for n in ("P3", "P4", "T1", "T2")],
        edges=[make_edge("P3", "P4"), make_edge("P3", "T2"), make_edge("P4", "T2"), make_edge("T1", "T2")],
        objectives=[],
    )
    assert c.direct_prerequisites("T2") == ("P3", "P4", "T1")
    assert c.all_prerequisites("T2") == ("P3", "P4", "T1")
    assert c.teaching_order().index("P3") < c.teaching_order().index("P4") < c.teaching_order().index("T2")


def test_curriculum_without_edges_or_objectives(make_curriculum):
    c = make_curriculum(edges=[], objectives=[])
    assert c.direct_prerequisites("T2") == ()
    assert c.all_prerequisites("T2") == ()
    assert c.teaching_order() == ("P2", "T1", "T2")  # ID order when nothing constrains it


def test_records_accept_plain_strings_and_lists(make_node):
    node = make_node("T3", node_role="diagnostic_target", review_status="accepted", superseded_by=["T2"])
    assert node.node_role is NodeRole.DIAGNOSTIC_TARGET
    assert node.review_status is ReviewStatus.ACCEPTED
    assert node.superseded_by == ("T2",)
    anchor = OfficialAnchor("S2", 4, [1, 4], 32)
    assert anchor.outcome_numbers == (1, 4)


def test_records_are_immutable(make_node):
    with pytest.raises(dataclasses.FrozenInstanceError):
        make_node().label = "changed"


def test_new_records_default_to_unreviewed(make_node, make_edge):
    assert make_node().review_status is ReviewStatus.UNREVIEWED
    assert make_edge("T1", "T2").review_status is ReviewStatus.UNREVIEWED


# --- Graph edge cases ------------------------------------------------------------------------


def test_cycle_is_rejected(make_curriculum, make_edge):
    with pytest.raises(ValueError, match=r"cycle involving \['T1', 'T2'\]"):
        make_curriculum(edges=[make_edge("P2", "T1"), make_edge("T1", "T2"), make_edge("T2", "T1")])


def test_longer_cycle_is_rejected(make_curriculum, make_edge):
    with pytest.raises(ValueError, match="cycle"):
        make_curriculum(edges=[make_edge("P2", "T1"), make_edge("T1", "T2"), make_edge("T2", "P2")])


def test_self_edge_is_rejected():
    with pytest.raises(ValueError, match="own prerequisite"):
        PrerequisiteEdge("T1", "T1", "x")


def test_duplicate_edge_is_rejected(make_curriculum, make_edge):
    with pytest.raises(ValueError, match="duplicate prerequisite edge P2->T1"):
        make_curriculum(edges=[make_edge("P2", "T1"), make_edge("P2", "T1")])


def test_edge_to_unknown_node_is_rejected(make_curriculum, make_edge):
    with pytest.raises(ValueError, match="unknown node 'T9'"):
        make_curriculum(edges=[make_edge("T1", "T9")])


def test_query_for_unknown_node_is_rejected(make_curriculum):
    with pytest.raises(ValueError, match="unknown concept node 'T9'"):
        make_curriculum().all_prerequisites("T9")


# --- Hierarchy edge cases --------------------------------------------------------------------


def test_duplicate_concept_id_is_rejected(make_curriculum, make_node):
    with pytest.raises(ValueError, match="duplicate concept node id 'T1'"):
        make_curriculum(concept_nodes=[make_node("T1"), make_node("T1")], edges=[], objectives=[])


def test_concept_with_unknown_topic_is_rejected(make_curriculum, make_node):
    with pytest.raises(ValueError, match="concept node 'T2': unknown parent 'NOPE'"):
        make_curriculum(concept_nodes=[make_node("P2", topic_id="PHY1-CH02-TP01"), make_node("T1"),
                                       make_node("T2", topic_id="NOPE")])


def test_subject_must_belong_to_this_curriculum_version(make_curriculum):
    with pytest.raises(ValueError, match="subject 'PHY': unknown parent 'CURV-OTHER'"):
        make_curriculum(subjects=[Subject("PHY", "Physics", "CURV-OTHER", order=1)])


def test_sibling_order_must_be_unique(make_curriculum):
    topics = [
        Topic("PHY1-CH02-TP01", "A", "PHY1-CH02", order=1),
        Topic("PHY1-CH04-TP01", "B", "PHY1-CH04", order=1),
        Topic("PHY1-CH04-TP02", "C", "PHY1-CH04", order=1),
    ]
    with pytest.raises(ValueError, match="order 1 already used under 'PHY1-CH04'"):
        make_curriculum(topics=topics)


def test_objective_for_unknown_node_is_rejected(make_curriculum):
    anchor = OfficialAnchor("S2", 4, (3,), 32)
    with pytest.raises(ValueError, match="learning objective 'LO-T4-01': unknown parent 'T4'"):
        make_curriculum(objectives=[LearningObjective("LO-T4-01", "T4", "x", True, anchor)])


def test_superseded_by_must_reference_existing_nodes(make_curriculum, make_node):
    nodes = [make_node("P2", topic_id="PHY1-CH02-TP01"), make_node("T1"), make_node("T2", superseded_by=["T5"])]
    with pytest.raises(ValueError, match="superseded_by unknown"):
        make_curriculum(concept_nodes=nodes)


# --- Record edge cases -----------------------------------------------------------------------


@pytest.mark.parametrize("bad_id", ["", "T 2", None])
def test_blank_spaced_or_missing_ids_are_rejected(make_node, bad_id):
    with pytest.raises(ValueError, match=r"ConceptNode\.concept_node_id: (must be a non-empty|expected str)"):
        dataclasses.replace(make_node(), concept_node_id=bad_id)


def test_slice_role_must_match_id_prefix(make_node):
    with pytest.raises(ValueError, match="T1: role must be diagnostic_target"):
        make_node("T1", node_role=NodeRole.PREREQUISITE_CHECK)


def test_role_is_free_outside_the_p_t_convention(make_node):
    assert make_node("ENERGY-1", node_role=NodeRole.PREREQUISITE_CHECK).node_role is NodeRole.PREREQUISITE_CHECK


def test_invalid_enum_value_is_rejected(make_node):
    with pytest.raises(ValueError, match="review_status: invalid value 'approved'"):
        make_node(review_status="approved")


@pytest.mark.parametrize("field, value, message", [
    ("node_role", None, "node_role: invalid value None"),
    ("superseded_by", "T2", "superseded_by: must be a list, got 'T2'"),
    ("official_anchor", {}, "official_anchor: expected OfficialAnchor, got dict"),
    ("label", None, "label: expected str, got NoneType"),
    ("scope_notes", 5, "scope_notes: expected str, got int"),
])
def test_wrong_types_from_plain_data_are_rejected(make_node, field, value, message):
    # Seed data (#7) arrives as plain values; a bare string must never pass as a list.
    node = make_node("X1", node_role=NodeRole.PREREQUISITE_CHECK)
    with pytest.raises(ValueError, match=message):
        dataclasses.replace(node, **{field: value})


@pytest.mark.parametrize("make, message", [
    (lambda: Subject("PHY", "Physics", "CURV", order="1"), "order: expected int, got str"),
    (lambda: Subject("PHY", "Physics", "CURV", order=True), "order: expected int, got bool"),
    (lambda: LearningObjective("LO-1", "T2", "x", "no", OfficialAnchor("S2", 4, (), 32)), "is_placeholder: expected bool"),
    (lambda: OfficialAnchor(None, 4, (), 32), "source_ref: expected str, got NoneType"),
    (lambda: OfficialAnchor("S2", 4, (3, "4"), 32), "outcome_numbers: expected int, got str"),
])
def test_scalar_types_are_enforced(make, message):
    with pytest.raises(ValueError, match=message):
        make()


def test_optional_fields_accept_none(make_node):
    assert make_node(scope_notes=None).scope_notes is None


def test_anchor_requires_source():
    with pytest.raises(ValueError, match="source_ref"):
        OfficialAnchor(" ", 4, (), 32)
