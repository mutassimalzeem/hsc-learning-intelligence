"""Curriculum domain: hierarchy, concept nodes, learning objectives and prerequisite graph.

Implements section 4 of docs/BACKEND_CONTRACTS_V1.md (proposed, pending Zeem's review).
Pure domain code: no database, HTTP or framework imports. Every concept node, edge and
objective is provisional until a qualified Physics teacher reviews it.

Invariant violations raise ValueError. Swap to the shared domain exceptions once
feat/shared-error-handling (Zeem) defines them.
"""

import re
from collections.abc import Iterable
from dataclasses import dataclass, fields
from enum import Enum
from types import UnionType
from typing import get_args, get_origin


class CurriculumStatus(str, Enum):
    PROVISIONAL = "provisional"
    VERIFIED = "verified"
    RETIRED = "retired"


class NodeRole(str, Enum):
    PREREQUISITE_CHECK = "prerequisite_check"
    DIAGNOSTIC_TARGET = "diagnostic_target"


class ReviewStatus(str, Enum):
    """Blueprint section 6 reviewer dispositions, used for nodes and edges."""

    UNREVIEWED = "unreviewed"
    ACCEPTED = "accepted"
    REFINE = "refine"
    SPLIT = "split"
    NARROWED = "narrowed"
    REJECTED_OR_DEFERRED = "rejected_or_deferred"


class ObjectiveDisposition(str, Enum):
    PENDING = "pending"
    ACCEPT = "accept"
    REFINE_WORDING_OR_BOUNDARIES = "refine_wording_or_boundaries"
    SPLIT_NODE = "split_node"
    NARROW_SCOPE = "narrow_scope"
    REJECT_OR_DEFER = "reject_or_defer"


_ID = re.compile(r"^\S+$")
# Contract I-3: in the current slice, P* nodes are prerequisite checks and T* nodes are targets.
_SLICE_ROLE = {"P": NodeRole.PREREQUISITE_CHECK, "T": NodeRole.DIAGNOSTIC_TARGET}
_SLICE_NODE_ID = re.compile(r"^([PT])\d+$")


def normalize(record) -> None:
    """Check each field against its annotation, coercing where the intent is unambiguous.

    Strings become enums, lists become tuples (and their items enums where annotated); a bare
    string is never accepted as a list. Optional (`X | None`) fields may be None. ID fields must
    be non-empty and space-free. Shared by the frozen dataclasses in this package so records
    loaded from plain data (seeds, JSON) end up immutable and typed.
    """
    for f in fields(record):
        where = f"{type(record).__name__}.{f.name}"
        value = getattr(record, f.name)
        expected = f.type
        if get_origin(expected) is UnionType:
            if value is None:
                continue
            expected = next(a for a in get_args(expected) if a is not type(None))
        if get_origin(expected) is tuple:
            if isinstance(value, (str, bytes)) or not isinstance(value, Iterable):
                raise ValueError(f"{where}: must be a list, got {value!r}")
            item_type = get_args(expected)[0]
            value = tuple(_coerce(where, item_type, v) for v in value)
        else:
            value = _coerce(where, expected, value)
        if f.name.endswith("_id") and not _ID.match(value):
            raise ValueError(f"{where}: must be a non-empty string without spaces")
        object.__setattr__(record, f.name, value)


def _coerce(where: str, expected, value):
    if isinstance(expected, type) and issubclass(expected, Enum):
        try:
            return expected(value)
        except ValueError:
            raise ValueError(f"{where}: invalid value {value!r}") from None
    # bool is an int subclass; never let True stand in for a number.
    if isinstance(expected, type) and (not isinstance(value, expected) or (expected is int and isinstance(value, bool))):
        raise ValueError(f"{where}: expected {expected.__name__}, got {type(value).__name__}")
    return value


@dataclass(frozen=True)
class OfficialAnchor:
    """Where an official curriculum source supports a record (e.g. NCTB S2, viewer p.32)."""

    source_ref: str
    chapter_number: int
    outcome_numbers: tuple[int, ...]
    viewer_page: int
    printed_page: int | None = None

    def __post_init__(self):
        normalize(self)
        if not self.source_ref.strip():
            raise ValueError("OfficialAnchor.source_ref: required")


@dataclass(frozen=True)
class CurriculumVersion:
    curriculum_version_id: str
    authority: str
    title: str
    source_ref: str
    version_label: str
    applicability_notes: str
    status: CurriculumStatus = CurriculumStatus.PROVISIONAL
    textbook_edition: str | None = None

    def __post_init__(self):
        normalize(self)


@dataclass(frozen=True)
class Subject:
    subject_id: str
    title: str
    curriculum_version_id: str
    order: int
    official_anchor: OfficialAnchor | None = None

    def __post_init__(self):
        normalize(self)


@dataclass(frozen=True)
class Paper:
    paper_id: str
    title: str
    subject_id: str
    order: int
    official_anchor: OfficialAnchor | None = None

    def __post_init__(self):
        normalize(self)


@dataclass(frozen=True)
class Chapter:
    chapter_id: str
    title: str
    paper_id: str
    order: int
    chapter_number: int
    official_anchor: OfficialAnchor | None = None

    def __post_init__(self):
        normalize(self)


@dataclass(frozen=True)
class Topic:
    """A reviewable grouping inside a chapter; not an official NCTB unit."""

    topic_id: str
    title: str
    chapter_id: str
    order: int
    official_anchor: OfficialAnchor | None = None

    def __post_init__(self):
        normalize(self)


@dataclass(frozen=True)
class ConceptNode:
    concept_node_id: str
    label: str
    node_role: NodeRole
    topic_id: str
    learning_focus: str
    official_anchor: OfficialAnchor
    review_status: ReviewStatus = ReviewStatus.UNREVIEWED
    scope_notes: str | None = None
    superseded_by: tuple[str, ...] = ()

    def __post_init__(self):
        normalize(self)
        match = _SLICE_NODE_ID.match(self.concept_node_id)
        if match and self.node_role is not _SLICE_ROLE[match.group(1)]:
            raise ValueError(
                f"ConceptNode {self.concept_node_id}: role must be {_SLICE_ROLE[match.group(1)].value}"
            )


@dataclass(frozen=True)
class PrerequisiteEdge:
    """A direct, proposed instructional dependency: from_node_id must come before to_node_id."""

    from_node_id: str
    to_node_id: str
    rationale: str
    review_status: ReviewStatus = ReviewStatus.UNREVIEWED

    def __post_init__(self):
        normalize(self)
        if self.from_node_id == self.to_node_id:
            raise ValueError(f"PrerequisiteEdge {self.from_node_id}: a node cannot be its own prerequisite")


@dataclass(frozen=True)
class LearningObjective:
    learning_objective_id: str
    concept_node_id: str
    text: str
    is_placeholder: bool
    official_anchor: OfficialAnchor
    review_disposition: ObjectiveDisposition = ObjectiveDisposition.PENDING

    def __post_init__(self):
        normalize(self)


def _index(records: Iterable, id_field: str, kind: str) -> dict:
    index = {}
    for record in records:
        key = getattr(record, id_field)
        if key in index:
            raise ValueError(f"duplicate {kind} id {key!r}")
        index[key] = record
    return index


def _check_parents(records: dict, parent_field: str, parents: dict, kind: str) -> None:
    orders: set[tuple[str, int]] = set()
    for key, record in records.items():
        parent = getattr(record, parent_field)
        if parent not in parents:
            raise ValueError(f"{kind} {key!r}: unknown parent {parent!r}")
        order = getattr(record, "order", None)
        if order is not None:
            if (parent, order) in orders:
                raise ValueError(f"{kind} {key!r}: order {order} already used under {parent!r}")
            orders.add((parent, order))


class Curriculum:
    """One curriculum version's validated hierarchy and prerequisite graph (contract I-1 to I-3)."""

    def __init__(
        self,
        version: CurriculumVersion,
        subjects: Iterable[Subject],
        papers: Iterable[Paper],
        chapters: Iterable[Chapter],
        topics: Iterable[Topic],
        concept_nodes: Iterable[ConceptNode],
        edges: Iterable[PrerequisiteEdge] = (),
        objectives: Iterable[LearningObjective] = (),
    ):
        self.version = version
        self.subjects = _index(subjects, "subject_id", "subject")
        self.papers = _index(papers, "paper_id", "paper")
        self.chapters = _index(chapters, "chapter_id", "chapter")
        self.topics = _index(topics, "topic_id", "topic")
        self.concept_nodes = _index(concept_nodes, "concept_node_id", "concept node")
        self.objectives = _index(objectives, "learning_objective_id", "learning objective")

        _check_parents(self.subjects, "curriculum_version_id", {version.curriculum_version_id: version}, "subject")
        _check_parents(self.papers, "subject_id", self.subjects, "paper")
        _check_parents(self.chapters, "paper_id", self.papers, "chapter")
        _check_parents(self.topics, "chapter_id", self.chapters, "topic")
        _check_parents(self.concept_nodes, "topic_id", self.topics, "concept node")
        _check_parents(self.objectives, "concept_node_id", self.concept_nodes, "learning objective")

        for node in self.concept_nodes.values():
            unknown = [n for n in node.superseded_by if n not in self.concept_nodes]
            if unknown:
                raise ValueError(f"concept node {node.concept_node_id!r}: superseded_by unknown {unknown}")

        self._prerequisites: dict[str, set[str]] = {n: set() for n in self.concept_nodes}
        self.edges: tuple[PrerequisiteEdge, ...] = tuple(edges)
        for edge in self.edges:
            for end in (edge.from_node_id, edge.to_node_id):
                if end not in self.concept_nodes:
                    raise ValueError(f"prerequisite edge {edge.from_node_id}->{edge.to_node_id}: unknown node {end!r}")
            if edge.from_node_id in self._prerequisites[edge.to_node_id]:
                raise ValueError(f"duplicate prerequisite edge {edge.from_node_id}->{edge.to_node_id}")
            self._prerequisites[edge.to_node_id].add(edge.from_node_id)

        self._order = self._topological_order()

    def _topological_order(self) -> tuple[str, ...]:
        """Kahn's algorithm, ties broken by ID so the order is deterministic; also detects cycles."""
        remaining = {node: set(prereqs) for node, prereqs in self._prerequisites.items()}
        order: list[str] = []
        ready = sorted(n for n, prereqs in remaining.items() if not prereqs)
        while ready:
            node = ready.pop(0)
            order.append(node)
            del remaining[node]
            newly_ready = [n for n, prereqs in remaining.items() if node in prereqs and len(prereqs) == 1]
            for prereqs in remaining.values():
                prereqs.discard(node)
            ready = sorted(ready + newly_ready)
        if remaining:
            raise ValueError(f"prerequisite cycle involving {sorted(remaining)}")
        return tuple(order)

    def node(self, concept_node_id: str) -> ConceptNode:
        try:
            return self.concept_nodes[concept_node_id]
        except KeyError:
            raise ValueError(f"unknown concept node {concept_node_id!r}") from None

    def direct_prerequisites(self, concept_node_id: str) -> tuple[str, ...]:
        self.node(concept_node_id)
        return tuple(sorted(self._prerequisites[concept_node_id]))

    def all_prerequisites(self, concept_node_id: str) -> tuple[str, ...]:
        """Transitive prerequisites, in teaching (topological) order."""
        self.node(concept_node_id)
        found: set[str] = set()
        stack = list(self._prerequisites[concept_node_id])
        while stack:
            current = stack.pop()
            if current not in found:
                found.add(current)
                stack.extend(self._prerequisites[current])
        return tuple(n for n in self._order if n in found)

    def dependents(self, concept_node_id: str) -> tuple[str, ...]:
        """Nodes that list this node as a direct prerequisite."""
        self.node(concept_node_id)
        return tuple(sorted(n for n, prereqs in self._prerequisites.items() if concept_node_id in prereqs))

    def teaching_order(self) -> tuple[str, ...]:
        return self._order

    def lineage(self, concept_node_id: str) -> tuple[Topic, Chapter, Paper, Subject]:
        """The hierarchy a concept belongs to, nearest first."""
        topic = self.topics[self.node(concept_node_id).topic_id]
        chapter = self.chapters[topic.chapter_id]
        paper = self.papers[chapter.paper_id]
        return topic, chapter, paper, self.subjects[paper.subject_id]

    def objectives_for(self, concept_node_id: str) -> tuple[LearningObjective, ...]:
        self.node(concept_node_id)
        return tuple(o for o in self.objectives.values() if o.concept_node_id == concept_node_id)
