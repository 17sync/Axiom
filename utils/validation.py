"""Reusable validation helpers for route input."""

import re
from datetime import datetime


EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def clean_text(value, *, required=True, max_length=500):
    """Normalize a text field and reject missing or oversized values."""
    value = (value or "").strip()
    if required and not value:
        raise ValueError("This field is required.")
    if len(value) > max_length:
        raise ValueError("This field is too long.")
    return value


def valid_email(value):
    """Return a normalized email or raise for malformed input."""
    email = clean_text(value, max_length=254).lower()
    if not EMAIL_PATTERN.fullmatch(email):
        raise ValueError("Enter a valid email address.")
    return email


def positive_int(value, *, minimum=1, maximum=100000):
    """Parse a bounded positive integer from request data."""
    try:
        number = int(value)
    except (TypeError, ValueError) as error:
        raise ValueError("Enter a valid number.") from error
    if not minimum <= number <= maximum:
        raise ValueError("Number is outside the allowed range.")
    return number


def optional_datetime(value):
    """Normalize an HTML datetime-local value for SQLite storage."""
    value = clean_text(value, required=False, max_length=32)
    if not value:
        return None
    try:
        return datetime.fromisoformat(value).isoformat(timespec="seconds")
    except ValueError as error:
        raise ValueError("Enter a valid date and time.") from error

