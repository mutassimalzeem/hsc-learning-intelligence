"""Shared domain exception hierarchy for pure backend domain modules.

Defines transport-independent domain errors aligned with section 11.1 of
``docs/BACKEND_CONTRACTS_V1.md``:

- ``ValidationError`` (``validation_error`` -> proposed HTTP 422)
- ``ConflictError`` (``conflict`` -> proposed HTTP 409)
- ``NotFoundError`` (``not_found`` -> proposed HTTP 404)

Boundary between domain errors and transport/API errors
-------------------------------------------------------
Only domain-level rule, state, and entity-lookup failures belong here.
Authentication (``unauthenticated``), authorization (``forbidden``), rate
limiting (``rate_limited``), dependency failures (``dependency_failure``), and
unhandled server errors (``internal_error``) belong strictly to the API or
application layer and must not subclass ``DomainError``.

HTTP status codes and ``trace_id`` generation also belong to the API layer.
API exception handlers can wrap ``err.to_dict()`` in the response envelope::

    {"error": {**err.to_dict(), "trace_id": trace_id}}

Backward compatibility with ``ValueError``
------------------------------------------
Existing modules (``curriculum.py``, ``items.py``) currently raise ``ValueError``
for validation failures. ``ValidationError`` inherits from both ``DomainError``
and ``ValueError`` so migrating those modules preserves compatibility with
callers and tests that still catch ``ValueError``. Catch ``DomainError`` before
``ValueError`` in callers that handle both. ``ConflictError`` and
``NotFoundError`` do not inherit from ``ValueError``.
"""

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import Enum
from typing import Any, ClassVar

__all__ = [
    "ConflictError",
    "DomainError",
    "DomainErrorCode",
    "ErrorDetail",
    "NotFoundError",
    "ValidationError",
]

_ALLOWED_DETAIL_KEYS = frozenset({"field", "issue"})


class DomainErrorCode(str, Enum):
    """Machine-readable codes for domain-level failures."""

    VALIDATION_ERROR = "validation_error"
    CONFLICT = "conflict"
    NOT_FOUND = "not_found"

    def __str__(self) -> str:
        return self.value


def _require_non_empty_str(value: Any, label: str) -> str:
    if not isinstance(value, str):
        raise TypeError(f"{label} must be a string, got {type(value).__name__}")
    stripped = value.strip()
    if not stripped:
        raise ValueError(f"{label} must be a non-empty string")
    return stripped


@dataclass(frozen=True)
class ErrorDetail:
    """Immutable, non-identifying structured context for a domain error."""

    field: str | None = None
    issue: str = ""

    def __post_init__(self) -> None:
        if self.field is not None:
            object.__setattr__(self, "field", _require_non_empty_str(self.field, "ErrorDetail.field"))
        object.__setattr__(self, "issue", _require_non_empty_str(self.issue, "ErrorDetail.issue"))

    def to_dict(self) -> dict[str, str]:
        """Return a fresh dictionary representation suitable for API serialization."""
        payload: dict[str, str] = {}
        if self.field is not None:
            payload["field"] = self.field
        payload["issue"] = self.issue
        return payload


def _normalize_message(message: str | None, default_message: str) -> str:
    if message is None:
        return default_message
    if not isinstance(message, str):
        raise TypeError(
            "DomainError message must be a safe string or None, "
            f"got {type(message).__name__}"
        )
    stripped = message.strip()
    return stripped if stripped else default_message


def _coerce_detail(item: ErrorDetail | Mapping[str, str]) -> ErrorDetail:
    if isinstance(item, ErrorDetail):
        return item
    if isinstance(item, Mapping):
        unknown_keys = sorted(set(item.keys()) - _ALLOWED_DETAIL_KEYS)
        if unknown_keys:
            raise ValueError(f"unsupported error detail keys: {unknown_keys}")
        if "issue" not in item:
            raise ValueError("error detail mapping must include 'issue'")
        return ErrorDetail(field=item.get("field"), issue=item["issue"])
    raise TypeError(f"error detail must be ErrorDetail or mapping, got {type(item).__name__}")


def _normalize_details(
    details: Sequence[ErrorDetail | Mapping[str, str]] | Iterable[ErrorDetail | Mapping[str, str]] | None,
    field: str | None,
    issue: str | None,
) -> tuple[ErrorDetail, ...]:
    if details is not None and (field is not None or issue is not None):
        raise ValueError("provide either details or field/issue, not both")
    if field is not None and issue is None:
        raise ValueError("issue is required when field is provided")
    if issue is not None:
        return (ErrorDetail(field=field, issue=issue),)
    if details is None:
        return ()
    if isinstance(details, (str, bytes, bytearray, Mapping)) or not isinstance(details, Iterable):
        raise TypeError("details must be a sequence or iterable of ErrorDetail or mapping objects")
    return tuple(_coerce_detail(item) for item in details)


class DomainError(Exception):
    """Base exception for expected domain validation, conflict and lookup failures.

    Never store or interpolate raw learner response text, personal information,
    or internal exception traces into ``message`` or ``details``.
    """

    code: ClassVar[DomainErrorCode]
    default_message: ClassVar[str] = "A domain rule was violated."

    def __init__(
        self,
        message: str | None = None,
        *,
        field: str | None = None,
        issue: str | None = None,
        details: Sequence[ErrorDetail | Mapping[str, str]] | None = None,
    ) -> None:
        cls_code = getattr(type(self), "code", None)
        if not isinstance(cls_code, DomainErrorCode):
            raise TypeError(
                f"{type(self).__name__} must define a DomainErrorCode; "
                "instantiate ValidationError, ConflictError, or NotFoundError."
            )
        safe_message = _normalize_message(message, self.default_message)
        normalized_details = _normalize_details(details, field, issue)
        self._message = safe_message
        self._details = normalized_details
        super().__init__(safe_message)

    @property
    def message(self) -> str:
        return self._message

    @property
    def details(self) -> tuple[ErrorDetail, ...]:
        return self._details

    def to_dict(self) -> dict[str, Any]:
        """Return a fresh transport-ready dictionary without HTTP status or trace_id."""
        return {
            "code": self.code.value,
            "message": self._message,
            "details": [detail.to_dict() for detail in self._details],
        }

    def __str__(self) -> str:
        return self._message

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"code={self.code.value!r}, "
            f"message={self._message!r}, "
            f"details={self._details!r})"
        )


class ValidationError(DomainError, ValueError):
    """Raised when input shape, types or domain validation rules fail."""

    code: ClassVar[DomainErrorCode] = DomainErrorCode.VALIDATION_ERROR
    default_message: ClassVar[str] = "Input validation failed."


class ConflictError(DomainError):
    """Raised when an operation conflicts with current domain state or invariants."""

    code: ClassVar[DomainErrorCode] = DomainErrorCode.CONFLICT
    default_message: ClassVar[str] = "Operation conflicts with the current domain state."


class NotFoundError(DomainError):
    """Raised when a requested domain entity does not exist."""

    code: ClassVar[DomainErrorCode] = DomainErrorCode.NOT_FOUND
    default_message: ClassVar[str] = "Requested resource was not found."
