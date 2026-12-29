"""Immutable interpretation values (backend contracts §7), not rules for deriving them."""

from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from enum import Enum
from typing import TypeVar

from app.domain.errors import ValidationError
from app.domain.items import ErrorCategory
from app.domain.misconceptions import MECHANICS_MISCONCEPTION_CATALOGUE, SLICE_CONCEPT_NODE_IDS


class OutcomeStatus(str, Enum):
    INSUFFICIENT_EVIDENCE = "insufficient_evidence"
    MIXED_EVIDENCE = "mixed_evidence"
    TENTATIVE_HYPOTHESIS = "tentative_hypothesis"
    PATTERN_SUPPORTED_FOR_REVIEW = "pattern_supported_for_review"
    NO_DETECTED_GAP = "no_detected_gap"


class HypothesisStatus(str, Enum):
    CANDIDATE = "candidate"
    TENTATIVE = "tentative"
    SUPPORTED_FOR_REVIEW = "supported_for_review"
    WEAKENED = "weakened"
    WITHHELD = "withheld"


class EvidenceRole(str, Enum):
    SUPPORTING = "supporting"
    CONTRADICTING = "contradicting"
    CONTEXT = "context"


class PrerequisiteStatus(str, Enum):
    FAILED = "failed"
    UNVERIFIED = "unverified"


class EvidencePartition(str, Enum):
    BASELINE = "baseline"
    POST_INTERVENTION = "post_intervention"


class NextStepKind(str, Enum):
    FOLLOW_UP_ITEM = "follow_up_item"
    PREREQUISITE_CHECK = "prerequisite_check"
    TEACHER_REVIEW = "teacher_review"
    INTERVENTION = "intervention"


_E = TypeVar("_E", bound=Enum)
_T = TypeVar("_T")


def _enum(value: str, enum: type[_E], name: str) -> _E:
    # Enum's default ValueError echoes rejected input. Keep error details structural.
    try:
        return enum(value)
    except (ValueError, TypeError):
        raise ValidationError("Unknown interpretation value.", field=name, issue="invalid_value") from None


def _check_ref(value: str, name: str) -> None:
    if not isinstance(value, str) or not value or any(c.isspace() for c in value):
        raise ValidationError("Expected a nonempty reference without spaces.", field=name, issue="invalid_format")


def _check_node(value: str) -> None:
    if not isinstance(value, str) or value not in SLICE_CONCEPT_NODE_IDS:
        raise ValidationError("Unknown Mechanics node.", field="concept_node_id", issue="invalid_node")


def _snapshot(values: Iterable[_T], expected: type[_T], name: str) -> tuple[_T, ...]:
    if isinstance(values, (str, bytes, bytearray, Mapping)) or not isinstance(values, Iterable):
        raise ValidationError("Expected a collection.", field=name, issue="invalid_type")
    result = tuple(values)
    if any(not isinstance(value, expected) for value in result):
        raise ValidationError("Invalid collection entry.", field=name, issue="invalid_type")
    return result


def _check_unique(ids: Iterable[str], name: str) -> None:
    seen = set()
    for identifier in ids:
        if identifier in seen:
            raise ValidationError("Duplicate reference.", field=name, issue="duplicate")
        seen.add(identifier)


@dataclass(frozen=True)
class EvidenceLink:
    """Unresolved references. Optional notes are safe metadata, never learner text."""

    response_id: str
    role: EvidenceRole
    score_id: str | None = None
    note: str | None = field(default=None, repr=False)

    def __post_init__(self) -> None:
        _check_ref(self.response_id, "response_id")
        if self.score_id is not None:
            _check_ref(self.score_id, "score_id")
        object.__setattr__(self, "role", _enum(self.role, EvidenceRole, "role"))
        if self.note is not None:
            if not isinstance(self.note, str) or not self.note.strip():
                raise ValidationError("Expected a nonblank note.", field="note", issue="invalid_value")
            object.__setattr__(self, "note", self.note.strip())


@dataclass(frozen=True)
class PrerequisiteFlag:
    concept_node_id: str
    status: PrerequisiteStatus

    def __post_init__(self) -> None:
        _check_node(self.concept_node_id)
        object.__setattr__(self, "status", _enum(self.status, PrerequisiteStatus, "status"))


@dataclass(frozen=True)
class DiagnosticNextStep:
    kind: NextStepKind
    ref: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "kind", _enum(self.kind, NextStepKind, "kind"))
        _check_ref(self.ref, "ref")


@dataclass(frozen=True)
class Hypothesis:
    hypothesis_record_id: str
    error_category: ErrorCategory
    status: HypothesisStatus
    evidence_links: tuple[EvidenceLink, ...]
    misconception_id: str | None = None
    competing_hypothesis_record_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        _check_ref(self.hypothesis_record_id, "hypothesis_record_id")
        category = _enum(self.error_category, ErrorCategory, "error_category")
        object.__setattr__(self, "error_category", category)
        object.__setattr__(self, "status", _enum(self.status, HypothesisStatus, "status"))
        if category is ErrorCategory.CONCEPTUAL_MISCONCEPTION:
            if self.misconception_id is None:
                raise ValidationError("Conceptual hypothesis needs a reference.", field="misconception_id", issue="required")
            if self.misconception_id not in MECHANICS_MISCONCEPTION_CATALOGUE:
                raise ValidationError("Unknown misconception.", field="misconception_id", issue="unknown_reference")
        elif self.misconception_id is not None:
            raise ValidationError("Unexpected misconception reference.", field="misconception_id", issue="unexpected")

        links = _snapshot(self.evidence_links, EvidenceLink, "evidence_links")
        if not links:
            raise ValidationError("At least one evidence link is required.", field="evidence_links", issue="required")
        object.__setattr__(self, "evidence_links", links)

        name = "competing_hypothesis_record_ids"
        competitors = _snapshot(self.competing_hypothesis_record_ids, str, name)
        for competitor in competitors:
            _check_ref(competitor, name)
            if competitor == self.hypothesis_record_id:
                raise ValidationError("A hypothesis cannot compete with itself.", field=name, issue="self_reference")
        _check_unique(competitors, name)
        object.__setattr__(self, "competing_hypothesis_record_ids", competitors)


@dataclass(frozen=True)
class ConceptDiagnosis:
    concept_node_id: str
    outcome_status: OutcomeStatus
    hypotheses: tuple[Hypothesis, ...] = ()
    prerequisite_flags: tuple[PrerequisiteFlag, ...] = ()
    next_step: DiagnosticNextStep | None = None
    learner_message_key: str | None = None

    def __post_init__(self) -> None:
        _check_node(self.concept_node_id)
        object.__setattr__(self, "outcome_status", _enum(self.outcome_status, OutcomeStatus, "outcome_status"))
        hypotheses = _snapshot(self.hypotheses, Hypothesis, "hypotheses")
        flags = _snapshot(self.prerequisite_flags, PrerequisiteFlag, "prerequisite_flags")
        _check_unique((h.hypothesis_record_id for h in hypotheses), "hypotheses")
        _check_unique((flag.concept_node_id for flag in flags), "prerequisite_flags")
        object.__setattr__(self, "hypotheses", hypotheses)
        object.__setattr__(self, "prerequisite_flags", flags)
        if self.next_step is not None and not isinstance(self.next_step, DiagnosticNextStep):
            raise ValidationError("Expected a next-step reference.", field="next_step", issue="invalid_type")
        if self.learner_message_key is not None:
            _check_ref(self.learner_message_key, "learner_message_key")
            if self.learner_message_key in MECHANICS_MISCONCEPTION_CATALOGUE:
                raise ValidationError("Expected a template key.", field="learner_message_key", issue="invalid_reference")


@dataclass(frozen=True)
class DiagnosticInterpretation:
    """One partition of supplied interpretations; no inference or persistent result identity."""

    evidence_partition: EvidencePartition
    concept_diagnoses: tuple[ConceptDiagnosis, ...]

    def __post_init__(self) -> None:
        partition = _enum(self.evidence_partition, EvidencePartition, "evidence_partition")
        object.__setattr__(self, "evidence_partition", partition)
        diagnoses = _snapshot(self.concept_diagnoses, ConceptDiagnosis, "concept_diagnoses")
        if not diagnoses:
            raise ValidationError("At least one concept diagnosis is required.", field="concept_diagnoses", issue="required")
        _check_unique((diagnosis.concept_node_id for diagnosis in diagnoses), "concept_diagnoses")
        object.__setattr__(self, "concept_diagnoses", diagnoses)
