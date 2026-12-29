"""Immutable observations, not scores or diagnostic judgments (contracts §§3.4, 6.3)."""

from collections.abc import Mapping
from dataclasses import dataclass, field
from enum import Enum

from app.domain.curriculum import normalize
from app.domain.errors import ValidationError
from app.domain.items import ITEM_ID, ITEM_VERSION, SELECTED_RESPONSE_FORMATS, ItemVersion, ResponseFormat
from app.domain.misconceptions import SLICE_CONCEPT_NODE_IDS


class ResponseState(str, Enum):
    ANSWERED = "answered"
    SKIPPED = "skipped"
    TIMED_OUT = "timed_out"


class ConstructedState(str, Enum):
    PROVIDED = "provided"
    BLANK = "blank"
    MISSING = "missing"


class AssessmentStage(str, Enum):
    PREREQUISITE_CHECK = "prerequisite_check"
    INITIAL_DIAGNOSTIC = "initial_diagnostic"
    CONTRAST_FOLLOWUP = "contrast_followup"
    COMPETING_CAUSE_PROBE = "competing_cause_probe"
    GUIDED_REPAIR = "guided_repair"
    UNCUED_TRANSFER = "uncued_transfer"
    DELAYED_REASSESSMENT = "delayed_reassessment"


class HintOrRepairExposure(str, Enum):
    NONE = "none"
    NEUTRAL_CLARIFICATION = "neutral_clarification"
    PREREQUISITE_SUPPLIED = "prerequisite_supplied"
    HINT_SHOWN = "hint_shown"
    WORKED_EXAMPLE_SHOWN = "worked_example_shown"
    REPAIR_ASSIGNED = "repair_assigned"
    REPAIR_COMPLETED = "repair_completed"


def _normalize(record) -> None:
    # The shared normalizer can quote rejected values. Never echo learner input.
    try:
        normalize(record)
    except ValueError:
        raise ValidationError(f"Invalid {type(record).__name__} fields.") from None


@dataclass(frozen=True)
class ItemProvenance:
    """Read-only projection of a pinned item, also usable for synthetic placeholders."""

    item_id: str
    item_version: str
    item_family_id: str
    response_format: ResponseFormat
    concept_node_ids: tuple[str, ...]

    @classmethod
    def from_item(cls, item: ItemVersion) -> "ItemProvenance":
        return cls(item.item_id, item.item_version, item.item_family_id, item.response_format, item.concept_node_ids)

    def __post_init__(self) -> None:
        if isinstance(self.concept_node_ids, Mapping):
            raise ValidationError("Expected a collection of concept node IDs.")
        _normalize(self)
        if not ITEM_ID.fullmatch(self.item_id):
            raise ValidationError("Invalid item_id.", field="item_id", issue="invalid_format")
        if not ITEM_VERSION.fullmatch(self.item_version):
            raise ValidationError("Invalid item_version.", field="item_version", issue="invalid_format")
        if not self.item_family_id.startswith("FAM-") or not self.item_family_id[4:].strip():
            raise ValidationError("Invalid item_family_id.", field="item_family_id", issue="invalid_format")
        nodes = self.concept_node_ids
        if not nodes or len(set(nodes)) != len(nodes) or not SLICE_CONCEPT_NODE_IDS.issuperset(nodes):
            raise ValidationError("Expected one or more distinct Mechanics concept node IDs.",
                                  field="concept_node_ids", issue="invalid_value")


@dataclass(frozen=True)
class ExposureContext:
    """Stage and exposure are independent: even an uncued transfer can follow repair."""

    assessment_stage: AssessmentStage
    hint_or_repair_exposure: HintOrRepairExposure
    intervention_assignment_id: str | None = None

    def __post_init__(self) -> None:
        _normalize(self)
        if self.assessment_stage in (
            AssessmentStage.GUIDED_REPAIR, AssessmentStage.UNCUED_TRANSFER, AssessmentStage.DELAYED_REASSESSMENT,
        ) and self.intervention_assignment_id is None:
            raise ValidationError("This assessment stage requires an intervention assignment.",
                                  field="intervention_assignment_id", issue="required")


@dataclass(frozen=True)
class ConstructedResponse:
    """Part 2 when requested. Preserve even whitespace verbatim if submitted blank."""

    state: ConstructedState
    text: str | None = field(default=None, repr=False)

    def __post_init__(self) -> None:
        _normalize(self)
        has_content = bool(self.text and self.text.strip())
        if (self.state is ConstructedState.PROVIDED) != has_content:
            raise ValidationError("Nonblank text is required exactly when reasoning is provided.")
        if self.state is ConstructedState.MISSING and self.text is not None:
            raise ValidationError("Missing reasoning cannot contain submitted text.")


@dataclass(frozen=True)
class DiagnosticEvidence:
    """One observation shared by both parts. Uncertainty is reported, never inferred."""

    item: ItemProvenance
    exposure: ExposureContext
    response_state: ResponseState
    selected_option_keys: tuple[str, ...] = field(default=(), repr=False)
    constructed_response: ConstructedResponse | None = None
    self_reported_uncertainty: bool = False

    def __post_init__(self) -> None:
        if isinstance(self.selected_option_keys, Mapping):
            raise ValidationError("Expected a collection of option keys.")
        _normalize(self)
        keys = self.selected_option_keys
        reason = self.constructed_response
        if self.response_state is not ResponseState.ANSWERED:
            if keys or (reason is not None and reason.state is ConstructedState.PROVIDED):
                raise ValidationError("Skipped or timed-out responses cannot contain answers.")
            return

        if any(not key.strip() for key in keys):
            raise ValidationError("Selected option keys cannot be blank.")
        fmt = self.item.response_format
        if fmt in SELECTED_RESPONSE_FORMATS:
            if not keys:
                raise ValidationError("An answered selection requires option keys.")
            if fmt in (ResponseFormat.SINGLE_SELECT_MCQ, ResponseFormat.MCQ_PLUS_CONSTRUCTED_REASON) and len(keys) != 1:
                raise ValidationError("An answered single-choice question requires one option key.")
        elif keys or reason is None:
            raise ValidationError("This format requires a constructed component and no option keys.")
        if fmt is ResponseFormat.MCQ_PLUS_CONSTRUCTED_REASON and reason is None:
            raise ValidationError("Record the requested reasoning state, including when missing.")


def validate_response_id(response_id: str) -> None:
    """Check reference shape only, not existence or ownership."""
    if not isinstance(response_id, str) or not response_id or any(c.isspace() for c in response_id):
        raise ValidationError("Invalid response reference.", field="response_id", issue="invalid_format")


@dataclass(frozen=True)
class IdentifiedDiagnosticEvidence:
    """Associate a caller-supplied response reference with an unchanged raw observation."""

    response_id: str
    evidence: DiagnosticEvidence

    def __post_init__(self) -> None:
        validate_response_id(self.response_id)
        if not isinstance(self.evidence, DiagnosticEvidence):
            raise ValidationError("Expected diagnostic evidence.", field="evidence", issue="invalid_type")


def validate_evidence_against_item(evidence: DiagnosticEvidence, item: ItemVersion) -> None:
    """Check provenance and option references against a caller-supplied version, not its answer key."""
    if evidence.item != ItemProvenance.from_item(item):
        raise ValidationError(
            "Evidence provenance does not match the supplied item version.",
            field="item", issue="provenance_mismatch",
        )

    selected = evidence.selected_option_keys
    if len(set(selected)) != len(selected):
        raise ValidationError(
            "Selected option keys must be distinct.",
            field="selected_option_keys", issue="duplicate",
        )
    if not {option.key for option in item.options}.issuperset(selected):
        raise ValidationError(
            "Selected option key not found on the supplied item version.",
            field="selected_option_keys", issue="unknown_key",
        )