"""Server-side validation helpers for algorithm parameters.

Algorithm modules in ``opencv/`` stay independent from Django; views and
forms use these helpers to reject untrusted browser input before calling
an algorithm.
"""

from __future__ import annotations

import math


class ParameterValidationError(ValueError):
    """A user-correctable algorithm parameter problem."""


def validate_int(value, *, name: str, minimum: int, maximum: int) -> int:
    """Return ``value`` as an int within ``[minimum, maximum]``."""
    try:
        number = int(value)
    except (TypeError, ValueError) as exc:
        raise ParameterValidationError(
            f"{name} must be a whole number."
        ) from exc

    if number < minimum or number > maximum:
        raise ParameterValidationError(
            f"{name} must be between {minimum} and {maximum}."
        )
    return number


def validate_odd_int(value, *, name: str, minimum: int, maximum: int) -> int:
    """Return ``value`` as an odd int within ``[minimum, maximum]``."""
    number = validate_int(value, name=name, minimum=minimum, maximum=maximum)
    if number % 2 == 0:
        raise ParameterValidationError(f"{name} must be an odd number.")
    return number


def validate_float(value, *, name: str, minimum: float, maximum: float) -> float:
    """Return ``value`` as a finite float within ``[minimum, maximum]``."""
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ParameterValidationError(f"{name} must be a number.") from exc

    if not math.isfinite(number):
        raise ParameterValidationError(f"{name} must be a finite number.")
    if number < minimum or number > maximum:
        raise ParameterValidationError(
            f"{name} must be between {minimum} and {maximum}."
        )
    return number


def validate_choice(value, *, name: str, allowed) -> str:
    """Return ``value`` if it is one of ``allowed``."""
    if value not in allowed:
        choices = ", ".join(str(choice) for choice in allowed)
        raise ParameterValidationError(f"{name} must be one of: {choices}.")
    return value
