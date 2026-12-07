"""Shared domain errors (#feat/shared-error-handling): codes, hierarchy, safety and serialization."""

import dataclasses
import json

import pytest

from app.domain.errors import (
    ConflictError,
    DomainError,
    DomainErrorCode,
    ErrorDetail,
    NotFoundError,
    ValidationError,
)


# --- Error codes -----------------------------------------------------------------------------


def test_domain_error_codes_match_contract():
    assert DomainErrorCode.VALIDATION_ERROR == "validation_error"
    assert DomainErrorCode.CONFLICT == "conflict"
    assert DomainErrorCode.NOT_FOUND == "not_found"
    assert str(DomainErrorCode.VALIDATION_ERROR) == "validation_error"
    assert [code.value for code in DomainErrorCode] == [
        "validation_error",
        "conflict",
        "not_found",
    ]


def test_exception_classes_expose_stable_codes():
    assert ValidationError.code is DomainErrorCode.VALIDATION_ERROR
    assert ConflictError.code is DomainErrorCode.CONFLICT
    assert NotFoundError.code is DomainErrorCode.NOT_FOUND

    assert ValidationError().code == "validation_error"
    assert ConflictError().code == "conflict"
    assert NotFoundError().code == "not_found"


# --- Inheritance and catching behaviour ------------------------------------------------------


def test_all_domain_errors_inherit_from_domain_error():
    for exc_type in (ValidationError, ConflictError, NotFoundError):
        err = exc_type("Synthetic domain failure")
        assert isinstance(err, DomainError)
        assert isinstance(err, Exception)
        with pytest.raises(DomainError):
            raise err


def test_validation_error_remains_compatible_with_value_error():
    err = ValidationError("Synthetic invalid field", field="item_id", issue="invalid_format")
    assert isinstance(err, ValueError)
    assert isinstance(err, DomainError)

    with pytest.raises(ValueError, match="Synthetic invalid field"):
        raise err


def test_domain_error_catch_precedes_value_error_when_both_are_handled():
    caught = None
    try:
        raise ValidationError("Synthetic invalid field", field="item_id", issue="invalid_format")
    except DomainError as exc:
        caught = ("domain", exc.code.value)
    except ValueError:
        caught = ("value_error", None)

    assert caught == ("domain", "validation_error")


def test_conflict_and_not_found_are_not_value_errors():
    assert not issubclass(ConflictError, ValueError)
    assert not issubclass(NotFoundError, ValueError)
    assert not issubclass(NotFoundError, LookupError)


def test_domain_error_catch_does_not_swallow_programming_errors():
    for bug in (ValueError("plain value bug"), TypeError("type bug"), KeyError("missing"), RuntimeError("boom")):
        assert not isinstance(bug, DomainError)
        with pytest.raises(type(bug)):
            try:
                raise bug
            except DomainError:
                pytest.fail(f"DomainError must not catch {type(bug).__name__}")


def test_base_domain_error_cannot_be_instantiated_directly():
    with pytest.raises(TypeError, match="DomainErrorCode"):
        DomainError("Missing code")


def test_subclass_with_transport_or_non_domain_code_is_rejected():
    class FakeTransportError(DomainError):
        code = "internal_error"

    with pytest.raises(TypeError, match="DomainErrorCode"):
        FakeTransportError("Not a domain error")


def test_transport_error_codes_are_not_in_domain_error_codes():
    domain_codes = {code.value for code in DomainErrorCode}
    for api_only_code in ("unauthenticated", "forbidden", "rate_limited", "dependency_failure", "internal_error"):
        assert api_only_code not in domain_codes


def test_custom_subclass_inherits_parent_code_and_catching():
    class ImmutableItemError(ConflictError):
        default_message = "Exposed item version cannot be modified."

    err = ImmutableItemError(field="item_version", issue="immutable_after_exposure")
    assert err.code is DomainErrorCode.CONFLICT
    assert err.message == "Exposed item version cannot be modified."
    with pytest.raises(ConflictError):
        raise err


# --- Safe message behaviour ------------------------------------------------------------------


@pytest.mark.parametrize("exc_type", [ValidationError, ConflictError, NotFoundError])
def test_default_safe_message_is_used_when_omitted_or_blank(exc_type):
    for arg in (None, "", "   \t\n  "):
        err = exc_type(arg)
        assert err.message == exc_type.default_message
        assert str(err) == exc_type.default_message
        assert err.args == (exc_type.default_message,)


def test_message_is_trimmed_and_read_only():
    err = NotFoundError("  Requested concept node was not found.  ")
    assert err.message == "Requested concept node was not found."
    assert str(err) == "Requested concept node was not found."
    with pytest.raises(AttributeError):
        err.message = "overwritten"


# --- Structured details ----------------------------------------------------------------------


def test_details_default_to_empty_tuple():
    err = NotFoundError("Concept node was not found.")
    assert err.details == ()


def test_single_field_and_issue_shortcut():
    err = ConflictError(
        "Exposed item versions are immutable.",
        field="item_version",
        issue="immutable_after_exposure",
    )
    assert err.details == (ErrorDetail(field="item_version", issue="immutable_after_exposure"),)


def test_detail_without_field_is_supported():
    err = ConflictError("Prerequisite graph contains a cycle.", issue="prerequisite_cycle")
    assert err.details == (ErrorDetail(field=None, issue="prerequisite_cycle"),)
    assert err.details[0].to_dict() == {"issue": "prerequisite_cycle"}


def test_multiple_details_from_mappings_and_objects():
    err = ValidationError(
        "Item validation failed.",
        details=[
            ErrorDetail(field="stem", issue="required"),
            {"field": "item_version", "issue": "invalid_format"},
            {"issue": "missing_rubric"},
        ],
    )
    assert err.details == (
        ErrorDetail(field="stem", issue="required"),
        ErrorDetail(field="item_version", issue="invalid_format"),
        ErrorDetail(field=None, issue="missing_rubric"),
    )


@pytest.mark.parametrize(
    "kwargs",
    [
        {"field": "stem", "issue": "required", "details": [ErrorDetail(field="stem", issue="required")]},
        {"issue": "required", "details": [ErrorDetail(field="stem", issue="required")]},
        {"field": "stem"},
        {"details": [{"field": "stem"}]},
        {"details": [{"field": "stem", "issue": "   "}]},
        {"details": [{"field": "   ", "issue": "required"}]},
    ],
)
def test_invalid_detail_combinations_raise_value_error(kwargs):
    with pytest.raises(ValueError):
        ValidationError("Validation failed.", **kwargs)


@pytest.mark.parametrize(
    "bad_details",
    [
        "stem",
        b"stem",
        {"field": "stem", "issue": "required"},
        123,
        [123],
    ],
)
def test_non_collection_or_invalid_detail_items_raise_type_error(bad_details):
    with pytest.raises(TypeError):
        ValidationError("Validation failed.", details=bad_details)


# --- Serialization ---------------------------------------------------------------------------


def test_to_dict_matches_contract_domain_shape_without_trace_id():
    err = ConflictError(
        "Exposed item versions are immutable.",
        field="item_version",
        issue="immutable_after_exposure",
    )
    payload = err.to_dict()
    assert payload == {
        "code": "conflict",
        "message": "Exposed item versions are immutable.",
        "details": [{"field": "item_version", "issue": "immutable_after_exposure"}],
    }
    assert "trace_id" not in payload
    assert "http_status" not in payload
    assert json.loads(json.dumps(payload)) == payload


def test_to_dict_with_empty_details():
    err = NotFoundError("Concept node was not found.")
    assert err.to_dict() == {
        "code": "not_found",
        "message": "Concept node was not found.",
        "details": [],
    }


# --- Immutability and defensive copying ------------------------------------------------------


def test_error_detail_is_frozen():
    detail = ErrorDetail(field="stem", issue="required")
    with pytest.raises(dataclasses.FrozenInstanceError):
        detail.issue = "mutated"


def test_details_are_defensively_copied_on_input_and_output():
    detail_dict = {"field": "item_version", "issue": "immutable_after_exposure"}
    raw_list = [detail_dict]
    err = ConflictError("Conflict occurred.", details=raw_list)

    # Mutating caller inputs does not mutate the exception.
    detail_dict["issue"] = "tampered"
    raw_list.append({"field": "other", "issue": "tampered"})
    assert err.details == (ErrorDetail(field="item_version", issue="immutable_after_exposure"),)

    # Mutating serialized output does not mutate the exception.
    serialized = err.to_dict()
    serialized["code"] = "tampered"
    serialized["details"][0]["issue"] = "tampered"
    serialized["details"].append({"issue": "extra"})
    assert err.to_dict() == {
        "code": "conflict",
        "message": "Conflict occurred.",
        "details": [{"field": "item_version", "issue": "immutable_after_exposure"}],
    }

    with pytest.raises(AttributeError):
        err.details = ()


# --- Privacy and safe formatting boundaries --------------------------------------------------


@pytest.mark.parametrize(
    "bad_message",
    [
        {"constructed_response": "Synthetic learner explanation text"},
        ["Synthetic learner name"],
        RuntimeError("Sensitive internal trace or response text"),
        42,
    ],
)
def test_non_string_message_is_rejected_instead_of_auto_formatted(bad_message):
    with pytest.raises(TypeError):
        ValidationError(bad_message)


def test_extra_positional_arguments_are_rejected():
    with pytest.raises(TypeError):
        ValidationError("Safe message", "Sensitive learner response text")


def test_internal_cause_is_not_exposed_in_message_repr_or_serialization():
    secret = "synthetic-learner-response-or-db-trace"
    try:
        try:
            raise RuntimeError(secret)
        except RuntimeError as cause:
            raise NotFoundError("Requested assessment session was not found.") from cause
    except NotFoundError as err:
        assert secret not in err.message
        assert secret not in str(err)
        assert secret not in repr(err)
        assert secret not in json.dumps(err.to_dict())
        assert isinstance(err.__cause__, RuntimeError)


@pytest.mark.parametrize(
    "bad_key",
    ["value", "raw_value", "response_text", "student_name", "input"],
)
def test_detail_mapping_rejects_unexpected_keys_that_could_leak_response_content(bad_key):
    with pytest.raises(ValueError, match="unsupported error detail keys"):
        ValidationError(
            "Response validation failed.",
            details=[{
                "field": "constructed_response.text",
                "issue": "invalid",
                bad_key: "Synthetic sensitive learner response",
            }],
        )
