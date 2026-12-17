"""Sign-in form validation."""

from __future__ import annotations

import re

from pydantic import BaseModel, field_validator

from dzien.shared.validation import ValidationCode, invalid

PASSWORD_MIN_LENGTH = 8
_EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class Credentials(BaseModel):
    email: str
    password: str

    @field_validator("email")
    @classmethod
    def _check_email(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise invalid(ValidationCode.REQUIRED)
        if not _EMAIL_PATTERN.match(value):
            raise invalid(ValidationCode.EMAIL)
        return value.lower()

    @field_validator("password")
    @classmethod
    def _check_password(cls, value: str) -> str:
        if not value:
            raise invalid(ValidationCode.REQUIRED)
        if len(value) < PASSWORD_MIN_LENGTH:
            raise invalid(ValidationCode.PASSWORD_MIN, min=PASSWORD_MIN_LENGTH)
        return value
