"""Question (item) domain: one authored item version with options, key, rationale and tags.

Implements the content part of section 5.2 of docs/BACKEND_CONTRACTS_V1.md (proposed,
pending Zeem's review). "Question" in the task list is "item" in the specification
(contract conflict C10). Lifecycle, review and revision fields (status, first_exposed_at,
author, reviewer, review_history, revision_history) belong to question versioning (#6).

Pure domain code. Misconception tags are checked for format only: checking that they exist
needs the misconception catalogue from feat/misconception-library (Zeem).
"""

import re
from dataclasses import dataclass
from enum import Enum

from app.domain.curriculum import Curriculum, normalize
from app.domain.misconceptions import MECHANICS_MISCONCEPTION_CATALOGUE


class ResponseFormat(str, Enum):
    SINGLE_SELECT_MCQ = "single_select_mcq"
    MULTI_SELECT = "multi_select"
    TWO_TIER_SELECTED_RESPONSE = "two_tier_selected_response"
    MCQ_PLUS_CONSTRUCTED_REASON = "mcq_plus_constructed_reason"
    SHORT_CONSTRUCTED_RESPONSE = "short_constructed_response"
    STRUCTURED_INVENTORY_OR_LABELING = "structured_inventory_or_labeling"
    DIAGRAM_ANNOTATION_WITH_TEXT_EQUIVALENT = "diagram_annotation_with_text_equivalent"


SELECTED_RESPONSE_FORMATS = frozenset({
    ResponseFormat.SINGLE_SELECT_MCQ,
    ResponseFormat.MULTI_SELECT,
    ResponseFormat.TWO_TIER_SELECTED_RESPONSE,
    ResponseFormat.MCQ_PLUS_CONSTRUCTED_REASON,
})
_SINGLE_KEY_FORMATS = frozenset({ResponseFormat.SINGLE_SELECT_MCQ, ResponseFormat.MCQ_PLUS_CONSTRUCTED_REASON})


class OptionRole(str, Enum):
    CORRECT_ANSWER = "correct_answer"
    DISTRACTOR = "distractor"


class ErrorCategory(str, Enum):
    CONCEPTUAL_MISCONCEPTION = "conceptual_misconception"
    MISSING_PREREQUISITE_KNOWLEDGE = "missing_prerequisite_knowledge"
    MATHEMATICAL_ALGEBRAIC_ERROR = "mathematical_algebraic_error"
    UNIT_CONVERSION_ERROR = "unit_conversion_error"
    READING_LANGUAGE_MISUNDERSTANDING = "reading_language_misunderstanding"
    DIAGRAM_REPRESENTATION_MISUNDERSTANDING = "diagram_representation_misunderstanding"
    CARELESS_EXECUTION = "careless_execution"
    GUESSING = "guessing"
    INSUFFICIENT_EVIDENCE = "insufficient_evidence"


class Differentiation(str, Enum):
    CONFLATED = "conflated"
    DIFFERENTIATING = "differentiating"


class PracticeSuitability(str, Enum):
    UNSUITABLE = "unsuitable"
    SUITABLE_FOR_GUIDED_PRACTICE = "suitable_for_guided_practice"
    SUITABLE_FOR_INDEPENDENT_TRANSFER = "suitable_for_independent_transfer"
    SUITABLE_FOR_DELAYED_REASSESSMENT = "suitable_for_delayed_reassessment"
    RESTRICTED_HELD_OUT = "restricted_held_out"


class DiagnosticSuitability(str, Enum):
    UNSUITABLE = "unsuitable"
    PREREQUISITE_SCREENING_ONLY = "prerequisite_screening_only"
    REQUIRES_COMPANION_CONTRAST_OR_REASON = "requires_companion_contrast_or_reason"
    SUITABLE_AS_CONTRAST_PROBE = "suitable_as_contrast_probe"
    DIAGNOSTIC_CANDIDATE_AFTER_REVIEW = "diagnostic_candidate_after_review"


class Difficulty(str, Enum):
    """Provisional author estimate; always uncalibrated (spec section 14)."""

    FOUNDATIONAL = "foundational"
    CORE = "core"
    CHALLENGING = "challenging"


class CognitiveDemand(str, Enum):
    CONVENTION_AND_UNIT_CHECK = "convention_and_unit_check"
    QUALITATIVE_CONCEPT_DISCRIMINATION = "qualitative_concept_discrimination"
    CONTROLLED_VARIABLE_COMPARISON = "controlled_variable_comparison"
    REPRESENTATION_TRANSLATION = "representation_translation"
    INTERACTION_INVENTORY_AND_JUSTIFICATION = "interaction_inventory_and_justification"
    MULTI_STEP_SYNTHESIS_WITHIN_SLICE = "multi_step_synthesis_within_slice"


ITEM_ID = re.compile(r"^ITM-[A-Z0-9]+(-[A-Z0-9]+)+$")
ITEM_VERSION = re.compile(r"^v\d+\.\d+\.\d+(-[0-9A-Za-z.-]+)?$")
MISCONCEPTION_ID = re.compile(r"^MEC-[A-Z0-9]+-\d{3}$")


def _require_unique(values: tuple, label: str) -> None:
    duplicates = sorted({v for v in values if values.count(v) > 1})
    if duplicates:
        raise ValueError(f"{label}: duplicate values {duplicates}")


def _require_misconception_ids(values: tuple, label: str) -> None:
    bad_format = [v for v in values if not MISCONCEPTION_ID.match(v)]
    if bad_format:
        raise ValueError(f"{label}: not MEC-<node>-<nnn> ids {bad_format}")
    bad_reference = [v for v in values if v not in MECHANICS_MISCONCEPTION_CATALOGUE.by_id]
    if bad_reference:
        raise ValueError(
            f"{label}: misconception IDs not found in catalogue {bad_reference}",
        )


@dataclass(frozen=True)
class Option:
    key: str
    text: str
    role: OptionRole
    visual_label: str | None = None

    def __post_init__(self):
        normalize(self)
        if not self.key.strip() or not self.text.strip():
            raise ValueError("Option: key and text are required")


@dataclass(frozen=True)
class CorrectAnswer:
    selected_keys: tuple[str, ...] = ()
    constructed_response_rubric: str = ""

    def __post_init__(self):
        normalize(self)


@dataclass(frozen=True)
class DistractorRationale:
    """Why a wrong option is attractive; one distractor may link several hypotheses and causes."""

    option_or_pattern_id: str
    plausible_reasoning: str
    candidate_misconception_ids: tuple[str, ...]
    candidate_error_categories: tuple[ErrorCategory, ...]
    scientific_invalidation: str
    differentiation: Differentiation
    differentiation_note: str = ""

    def __post_init__(self):
        normalize(self)
        _require_misconception_ids(self.candidate_misconception_ids, f"distractor {self.option_or_pattern_id}")


@dataclass(frozen=True)
class CurriculumReference:
    source_ref: str
    version_label: str
    paper: str
    chapter_number: int
    outcome_numbers: tuple[int, ...]
    viewer_page: int
    printed_page: int | None = None
    applicability_status: str = "unverified_pending_cohort_textbook_check"

    def __post_init__(self):
        normalize(self)


@dataclass(frozen=True)
class ItemVersion:
    """One immutable authored state of a question (contract 5.2, content fields)."""

    item_id: str
    item_version: str
    item_family_id: str
    curriculum_reference: CurriculumReference
    subject: str
    paper: str
    chapter_or_topic: str
    concept_node_ids: tuple[str, ...]
    learning_objective_ids: tuple[str, ...]
    prerequisite_node_ids: tuple[str, ...]
    stem: str
    response_format: ResponseFormat
    requires_constructed_reason: bool
    options: tuple[Option, ...]
    correct_answer: CorrectAnswer
    answer_rationale: str
    distractor_rationales: tuple[DistractorRationale, ...]
    diagnostic_hypothesis_ids: tuple[str, ...]
    alternative_explanations: tuple[str, ...]
    distinguishing_evidence: str
    disconfirming_evidence: str
    practice_suitability: PracticeSuitability
    diagnostic_suitability: DiagnosticSuitability
    difficulty: Difficulty
    cognitive_demand: CognitiveDemand
    accessibility_notes: str
    language_notes: str
    representation_notes: str
    content_rights_or_source_notes: str
    suitability_notes: str | None = None

    def __post_init__(self):
        normalize(self)
        label = f"{self.item_id} {self.item_version}"
        if not ITEM_ID.match(self.item_id):
            raise ValueError(f"{label}: item_id must look like ITM-PHY1-T2-0001")
        if not ITEM_VERSION.match(self.item_version):
            raise ValueError(f"{label}: item_version must look like v1.0.0 or v0.1.0-draft")
        if not self.item_family_id.startswith("FAM-"):
            raise ValueError(f"{label}: item_family_id must start with FAM-")
        for name in ("subject", "paper", "chapter_or_topic", "stem", "answer_rationale",
                     "distinguishing_evidence", "disconfirming_evidence"):
            if not getattr(self, name).strip():
                raise ValueError(f"{label}: {name} is required")

        # Linked concepts and misconception tags (both may be several).
        if not self.concept_node_ids:
            raise ValueError(f"{label}: at least one concept_node_id is required")
        if not self.learning_objective_ids:
            raise ValueError(f"{label}: at least one learning_objective_id is required")
        for name in ("concept_node_ids", "learning_objective_ids", "prerequisite_node_ids", "diagnostic_hypothesis_ids"):
            _require_unique(getattr(self, name), f"{label}: {name}")
        _require_misconception_ids(self.diagnostic_hypothesis_ids, f"{label}: diagnostic_hypothesis_ids")
        if self.diagnostic_hypothesis_ids and not self.alternative_explanations:
            raise ValueError(f"{label}: tagged misconceptions need alternative_explanations")

        self._check_options_and_key(label)
        self._check_distractor_rationales(label)

    def _check_options_and_key(self, label: str) -> None:
        keys = tuple(o.key for o in self.options)
        _require_unique(keys, f"{label}: option keys")
        selected = self.correct_answer.selected_keys
        _require_unique(selected, f"{label}: correct_answer.selected_keys")
        is_selected_response = self.response_format in SELECTED_RESPONSE_FORMATS

        if is_selected_response:
            if len(self.options) < 2:
                raise ValueError(f"{label}: {self.response_format.value} needs at least 2 options")
            correct_keys = {o.key for o in self.options if o.role is OptionRole.CORRECT_ANSWER}
            if set(selected) != correct_keys or not selected:
                raise ValueError(
                    f"{label}: correct_answer.selected_keys {sorted(selected)} must equal the options "
                    f"marked correct_answer {sorted(correct_keys)}"
                )
            if self.response_format in _SINGLE_KEY_FORMATS and len(selected) != 1:
                raise ValueError(f"{label}: {self.response_format.value} needs exactly one correct key")
        elif self.options or selected:
            raise ValueError(f"{label}: {self.response_format.value} takes no options or selected keys")

        if self.response_format is ResponseFormat.MCQ_PLUS_CONSTRUCTED_REASON and not self.requires_constructed_reason:
            raise ValueError(f"{label}: mcq_plus_constructed_reason must require a constructed reason")
        needs_rubric = self.requires_constructed_reason or not is_selected_response
        if needs_rubric and not self.correct_answer.constructed_response_rubric.strip():
            raise ValueError(f"{label}: a constructed_response_rubric is required for this format")

    def _check_distractor_rationales(self, label: str) -> None:
        ids = tuple(r.option_or_pattern_id for r in self.distractor_rationales)
        _require_unique(ids, f"{label}: distractor_rationales")
        missing = sorted(o.key for o in self.options if o.role is OptionRole.DISTRACTOR and o.key not in ids)
        if missing:
            raise ValueError(f"{label}: distractors without a rationale {missing}")
        untagged = sorted({
            m for r in self.distractor_rationales for m in r.candidate_misconception_ids
            if m not in self.diagnostic_hypothesis_ids
        })
        if untagged:
            raise ValueError(f"{label}: distractor misconceptions {untagged} missing from diagnostic_hypothesis_ids")


def check_against_curriculum(item: ItemVersion, curriculum: Curriculum) -> None:
    """Contract I-4/I-5 for curriculum references: every linked node and objective exists,
    and each objective belongs to one of the item's own concept nodes."""
    label = f"{item.item_id} {item.item_version}"
    unknown_nodes = sorted(
        n for n in item.concept_node_ids + item.prerequisite_node_ids if n not in curriculum.concept_nodes
    )
    if unknown_nodes:
        raise ValueError(f"{label}: unknown concept nodes {unknown_nodes}")
    for objective_id in item.learning_objective_ids:
        objective = curriculum.objectives.get(objective_id)
        if objective is None:
            raise ValueError(f"{label}: unknown learning objective {objective_id!r}")
        if objective.concept_node_id not in item.concept_node_ids:
            raise ValueError(
                f"{label}: objective {objective_id} belongs to {objective.concept_node_id}, "
                f"which is not in concept_node_ids"
            )
