"""Form validation on top of Pydantic (the Python counterpart of Zod).

Forms raise `PydanticCustomError` with a `ValidationCode` as the error type, so the UI
can show a translated message next to the right field.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from pydantic import ValidationError
from pydantic_core import PydanticCustomError

from dzien.shared.i18n.strings import Strings


class ValidationCode(StrEnum):
    REQUIRED = "required"
    EMAIL = "email"
    PASSWORD_MIN = "password_min"
    MAX_LENGTH = "max_length"
    TIME = "time"


@dataclass(frozen=True, slots=True)
class FieldError:
    code: ValidationCode
    params: dict[str, int] = field(default_factory=dict[str, int])


def invalid(code: ValidationCode, **params: int) -> PydanticCustomError:
    """Builds the error a field validator raises."""
    return PydanticCustomError(code.value, code.value, dict(params))


def field_errors(error: ValidationError) -> dict[str, FieldError]:
    """First error per field, keyed by field name."""
    result: dict[str, FieldError] = {}
    for item in error.errors():
        location = item["loc"]
        name = str(location[0]) if location else ""
        if name in result:
            continue
        code = _code_of(item["type"])
        ctx = item.get("ctx") or {}
        params = {key: value for key, value in ctx.items() if isinstance(value, int)}
        result[name] = FieldError(code, params)
    return result


def message_for(s: Strings, error: FieldError) -> str:
    v = s.validation
    match error.code:
        case ValidationCode.REQUIRED:
            return v.required
        case ValidationCode.EMAIL:
            return v.email
        case ValidationCode.PASSWORD_MIN:
            return v.password_min.format(min=error.params.get("min", 0))
        case ValidationCode.MAX_LENGTH:
            return v.max_length.format(max=error.params.get("max", 0))
        case ValidationCode.TIME:
            return v.time


def _code_of(error_type: str) -> ValidationCode:
    try:
        return ValidationCode(error_type)
    except ValueError:
        # Built-in Pydantic errors (missing field, wrong type) read as "required".
        return ValidationCode.REQUIRED
