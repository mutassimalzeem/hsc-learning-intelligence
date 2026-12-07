"""Provisional Mechanics misconception catalogue for the eight-node slice.

Implements the misconception reference contract from section 4.6 of
``docs/BACKEND_CONTRACTS_V1.md`` using the 12 provisional candidates defined in
``docs/research/MECHANICS_MISCONCEPTION_TAXONOMY_V1.md``.

Pure domain code: no database, HTTP, or framework imports. All seeded entries
remain ``provisional`` and pending qualified Physics teacher review. Lifecycle
statuses reflect proposed contract question Q-Z2; this module intentionally
does not implement status transitions, teacher review workflows, empirical
prevalence claims, or diagnostic inference.
"""

from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass
from enum import Enum
import re
from types import MappingProxyType
from typing import Any

from app.domain.errors import ConflictError, NotFoundError, ValidationError

__all__ = [
    "MECHANICS_MISCONCEPTION_CATALOGUE",
    "MISCONCEPTION_ID_PATTERN",
    "MisconceptionCatalogue",
    "MisconceptionRecord",
    "MisconceptionStatus",
    "PROVISIONAL_MECHANICS_MISCONCEPTIONS",
    "SLICE_CONCEPT_NODE_IDS",
]

MISCONCEPTION_ID_PATTERN = re.compile(r"^MEC-[A-Z0-9]+-\d{3}$")

# Contract section 4.7: the eight Mechanics curriculum slice nodes (P1-P4, T1-T4).
SLICE_CONCEPT_NODE_IDS: frozenset[str] = frozenset({
    "P1",
    "P2",
    "P3",
    "P4",
    "T1",
    "T2",
    "T3",
    "T4",
})


class MisconceptionStatus(str, Enum):
    """Proposed misconception record lifecycle statuses (BACKEND_CONTRACTS_V1.md §4.6, Q-Z2)."""

    PROVISIONAL = "provisional"
    TEACHER_REVIEWED = "teacher_reviewed"
    REJECTED = "rejected"
    MERGED = "merged"
    RETIRED = "retired"

    def __str__(self) -> str:
        return self.value


def _validate_non_empty_str(value: Any, field: str) -> str:
    if not isinstance(value, str):
        raise ValidationError(
            f"{field} must be a string.",
            field=field,
            issue="invalid_type",
        )
    stripped = value.strip()
    if not stripped:
        raise ValidationError(
            f"{field} is required.",
            field=field,
            issue="required",
        )
    return stripped


def _validate_misconception_id(value: Any, field: str) -> str:
    if not isinstance(value, str) or not MISCONCEPTION_ID_PATTERN.match(value):
        raise ValidationError(
            f"{field} must match MEC-<node>-<nnn>.",
            field=field,
            issue="invalid_format",
        )
    return value


def _validate_concept_node_ids(values: Any) -> tuple[str, ...]:
    if isinstance(values, (str, bytes, bytearray, Mapping)) or not isinstance(values, Iterable):
        raise ValidationError(
            "concept_node_ids must be an iterable of node IDs.",
            field="concept_node_ids",
            issue="invalid_type",
        )
    normalized: list[str] = []
    seen: set[str] = set()
    for node_id in values:
        if not isinstance(node_id, str):
            raise ValidationError(
                "concept_node_ids entries must be strings.",
                field="concept_node_ids",
                issue="invalid_type",
            )
        if node_id not in SLICE_CONCEPT_NODE_IDS:
            raise ValidationError(
                "concept_node_ids must contain valid Mechanics slice node IDs.",
                field="concept_node_ids",
                issue="invalid_node",
            )
        if node_id in seen:
            raise ValidationError(
                "concept_node_ids must not contain duplicates.",
                field="concept_node_ids",
                issue="duplicate",
            )
        seen.add(node_id)
        normalized.append(node_id)
    if not normalized:
        raise ValidationError(
            "At least one concept_node_id is required.",
            field="concept_node_ids",
            issue="required",
        )
    return tuple(normalized)


def _coerce_status(value: Any) -> MisconceptionStatus:
    if isinstance(value, MisconceptionStatus):
        return value
    if isinstance(value, str):
        try:
            return MisconceptionStatus(value)
        except ValueError:
            pass
    raise ValidationError(
        "Invalid misconception status.",
        field="status",
        issue="invalid_value",
    )


@dataclass(frozen=True)
class MisconceptionRecord:
    """One immutable misconception catalogue entry aligned with contract section 4.6."""

    misconception_id: str
    concept_node_ids: tuple[str, ...]
    title: str
    status: MisconceptionStatus = MisconceptionStatus.PROVISIONAL
    merged_into: str | None = None

    def __post_init__(self) -> None:
        validated_id = _validate_misconception_id(self.misconception_id, "misconception_id")
        validated_nodes = _validate_concept_node_ids(self.concept_node_ids)
        validated_title = _validate_non_empty_str(self.title, "title")
        validated_status = _coerce_status(self.status)

        validated_merged_into: str | None = None
        if self.merged_into is not None:
            validated_merged_into = _validate_misconception_id(self.merged_into, "merged_into")

        if validated_status is MisconceptionStatus.MERGED:
            if validated_merged_into is None:
                raise ValidationError(
                    "merged_into is required when status is merged.",
                    field="merged_into",
                    issue="required",
                )
            if validated_merged_into == validated_id:
                raise ConflictError(
                    "A misconception record cannot merge into itself.",
                    field="merged_into",
                    issue="self_merge",
                )
        elif validated_merged_into is not None:
            raise ValidationError(
                "merged_into may only be set when status is merged.",
                field="merged_into",
                issue="unexpected_for_status",
            )

        object.__setattr__(self, "misconception_id", validated_id)
        object.__setattr__(self, "concept_node_ids", validated_nodes)
        object.__setattr__(self, "title", validated_title)
        object.__setattr__(self, "status", validated_status)
        object.__setattr__(self, "merged_into", validated_merged_into)


class MisconceptionCatalogue:
    """Immutable, deterministically ordered catalogue for looking up misconceptions."""

    def __init__(self, records: Iterable[MisconceptionRecord]) -> None:
        if isinstance(records, (str, bytes, bytearray, Mapping)) or not isinstance(records, Iterable):
            raise ValidationError(
                "records must be an iterable of MisconceptionRecord instances.",
                field="records",
                issue="invalid_type",
            )

        indexed: dict[str, MisconceptionRecord] = {}
        for item in records:
            if not isinstance(item, MisconceptionRecord):
                raise ValidationError(
                    "Catalogue entries must be MisconceptionRecord instances.",
                    field="records",
                    issue="invalid_type",
                )
            if item.misconception_id in indexed:
                raise ConflictError(
                    "Catalogue contains a duplicate misconception_id.",
                    field="misconception_id",
                    issue="duplicate",
                )
            indexed[item.misconception_id] = item

        ordered_ids = sorted(indexed)
        ordered_records = tuple(indexed[mid] for mid in ordered_ids)
        by_id = MappingProxyType({mid: indexed[mid] for mid in ordered_ids})

        _validate_merge_targets(ordered_records, by_id)

        by_node_lists: dict[str, list[MisconceptionRecord]] = {}
        for record in ordered_records:
            for node_id in record.concept_node_ids:
                by_node_lists.setdefault(node_id, []).append(record)
        by_node = MappingProxyType(
            {node_id: tuple(node_records) for node_id, node_records in sorted(by_node_lists.items())}
        )

        object.__setattr__(self, "_records", ordered_records)
        object.__setattr__(self, "_by_id", by_id)
        object.__setattr__(self, "_by_node", by_node)

    def __setattr__(self, name: str, value: Any) -> None:
        raise AttributeError("MisconceptionCatalogue is immutable")

    def __delattr__(self, name: str) -> None:
        raise AttributeError("MisconceptionCatalogue is immutable")

    @property
    def records(self) -> tuple[MisconceptionRecord, ...]:
        """All records in deterministic misconception_id order."""
        return self._records

    @property
    def by_id(self) -> Mapping[str, MisconceptionRecord]:
        """Read-only mapping from misconception_id to MisconceptionRecord."""
        return self._by_id

    def get(self, misconception_id: str) -> MisconceptionRecord:
        """Return one record by exact misconception_id, or raise NotFoundError."""
        lookup_id = _validate_non_empty_str(misconception_id, "misconception_id")
        try:
            return self._by_id[lookup_id]
        except KeyError:
            raise NotFoundError(
                "Requested misconception was not found.",
                field="misconception_id",
                issue="not_found",
            ) from None

    def for_node(self, concept_node_id: str) -> tuple[MisconceptionRecord, ...]:
        """Return records linked to a slice concept node in deterministic order."""
        lookup_node = _validate_non_empty_str(concept_node_id, "concept_node_id")
        if lookup_node not in SLICE_CONCEPT_NODE_IDS:
            raise NotFoundError(
                "Requested concept node was not found.",
                field="concept_node_id",
                issue="not_found",
            )
        return self._by_node.get(lookup_node, ())

    def __len__(self) -> int:
        return len(self._records)

    def __iter__(self) -> Iterator[MisconceptionRecord]:
        return iter(self._records)

    def __contains__(self, misconception_id: object) -> bool:
        return isinstance(misconception_id, str) and misconception_id in self._by_id

    def __repr__(self) -> str:
        return f"MisconceptionCatalogue(records={len(self._records)})"


def _validate_merge_targets(
    records: tuple[MisconceptionRecord, ...],
    by_id: Mapping[str, MisconceptionRecord],
) -> None:
    for record in records:
        if record.merged_into is None:
            continue
        seen = {record.misconception_id}
        target_id: str | None = record.merged_into
        while target_id is not None:
            if target_id in seen:
                raise ConflictError(
                    "Catalogue contains a cycle in merged_into references.",
                    field="merged_into",
                    issue="merge_cycle",
                )
            if target_id not in by_id:
                raise ConflictError(
                    "Merged misconception references an unknown target in the catalogue.",
                    field="merged_into",
                    issue="unknown_target",
                )
            seen.add(target_id)
            target_id = by_id[target_id].merged_into


# Seeded verbatim from docs/research/MECHANICS_MISCONCEPTION_TAXONOMY_V1.md (all provisional).
PROVISIONAL_MECHANICS_MISCONCEPTIONS: tuple[MisconceptionRecord, ...] = (
    MisconceptionRecord(
        misconception_id="MEC-P1-001",
        concept_node_ids=("P1",),
        title="Numerical value mistaken for physical quantity",
    ),
    MisconceptionRecord(
        misconception_id="MEC-P2-001",
        concept_node_ids=("P2",),
        title="Magnitude addition ignores direction",
    ),
    MisconceptionRecord(
        misconception_id="MEC-P3-001",
        concept_node_ids=("P3",),
        title="Negative acceleration always means slowing",
    ),
    MisconceptionRecord(
        misconception_id="MEC-P4-001",
        concept_node_ids=("P4",),
        title="Velocity-graph height mistaken for acceleration",
    ),
    MisconceptionRecord(
        misconception_id="MEC-T1-001",
        concept_node_ids=("T1",),
        title="Stationary contact cannot exert force",
    ),
    MisconceptionRecord(
        misconception_id="MEC-T1-002",
        concept_node_ids=("T1",),
        title="Motion arrow invented as an extra force",
    ),
    MisconceptionRecord(
        misconception_id="MEC-T2-001",
        concept_node_ids=("T2",),
        title="Steady motion requires a nonzero resultant",
    ),
    MisconceptionRecord(
        misconception_id="MEC-T2-002",
        concept_node_ids=("T2",),
        title="Zero resultant means no individual forces",
    ),
    MisconceptionRecord(
        misconception_id="MEC-T3-001",
        concept_node_ids=("T3",),
        title="Resultant fixes velocity rather than acceleration",
    ),
    MisconceptionRecord(
        misconception_id="MEC-T3-002",
        concept_node_ids=("T3",),
        title="More mass gives more acceleration for a fixed resultant",
    ),
    MisconceptionRecord(
        misconception_id="MEC-T4-001",
        concept_node_ids=("T4",),
        title="Stronger agent produces the larger paired force",
    ),
    MisconceptionRecord(
        misconception_id="MEC-T4-002",
        concept_node_ids=("T4",),
        title="Interaction pair cancels on one body",
    ),
)

MECHANICS_MISCONCEPTION_CATALOGUE = MisconceptionCatalogue(PROVISIONAL_MECHANICS_MISCONCEPTIONS)
