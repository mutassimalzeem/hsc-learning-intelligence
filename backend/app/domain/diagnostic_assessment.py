"""Explicitly supplied assessment judgments, separate from evidence and interpretation."""

from dataclasses import dataclass
from enum import Enum
from typing import TypeVar

from app.domain.errors import ValidationError
from app.domain.items import ITEM_ID, ITEM_VERSION


class SelectionAssessment(str, Enum):
    MATCHES_KEY = "matches_key"
    DOES_NOT_MATCH_KEY = "does_not_match_key"
    NOT_ASSESSED = "not_assessed"
    NOT_APPLICABLE = "not_applicable"
    NO_RESPONSE = "no_response"


class ReasoningAssessment(str, Enum):
    COMPATIBLE = "compatible"
    CONTRADICTORY = "contradictory"  # Scientifically incompatible (§6.4).
    UNCLEAR = "unclear"
    NOT_ASSESSED = "not_assessed"
    NOT_APPLICABLE = "not_applicable"
    MISSING = "missing"
    BLANK = "blank"
    IRRELEVANT = "irrelevant"
    PENDING_REVIEW = "pending_review"


class AssessmentStatus(str, Enum):
    NOT_ASSESSED = "not_assessed"
    PENDING_REVIEW = "pending_review"
    ASSESSED = "assessed"


class AssessmentSource(str, Enum):
    RULE = "rule"
    TEACHER = "teacher"


_E = TypeVar("_E", bound=Enum)


def _enum(value: str, enum: type[_E], name: str) -> _E:
    # Avoid including rejected input in an enum conversion exception.
    if isinstance(value, str):
        for member in enum:
            if member.value == value:
                return member
    raise ValidationError("Unknown assessment value.", field=name, issue="invalid_value")


@dataclass(frozen=True, kw_only=True)
class DiagnosticAssessment:
    """One supplied assessment. References are not resolved and no judgments are derived."""

    response_id: str
    item_id: str
    item_version: str
    selected_response_outcome: SelectionAssessment
    reasoning_assessment: ReasoningAssessment
    status: AssessmentStatus
    scored_by: AssessmentSource | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.response_id, str) or not self.response_id or any(c.isspace() for c in self.response_id):
            raise ValidationError("Invalid response reference.", field="response_id", issue="invalid_format")
        if not isinstance(self.item_id, str) or not ITEM_ID.fullmatch(self.item_id):
            raise ValidationError("Invalid item reference.", field="item_id", issue="invalid_format")
        if not isinstance(self.item_version, str) or not ITEM_VERSION.fullmatch(self.item_version):
            raise ValidationError("Invalid item version.", field="item_version", issue="invalid_format")

        selection = _enum(self.selected_response_outcome, SelectionAssessment, "selected_response_outcome")
        reasoning = _enum(self.reasoning_assessment, ReasoningAssessment, "reasoning_assessment")
        object.__setattr__(self, "selected_response_outcome", selection)
        object.__setattr__(self, "reasoning_assessment", reasoning)
        object.__setattr__(self, "status", _enum(self.status, AssessmentStatus, "status"))
        if self.scored_by is not None:
            object.__setattr__(self, "scored_by", _enum(self.scored_by, AssessmentSource, "scored_by"))
