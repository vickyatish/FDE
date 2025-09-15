"""Dispatcher module for sorting packages based on size and mass.

Public API:
- sort(width, height, length, mass) -> str

A package is dispatched into one of three stacks:
- "STANDARD": not bulky and not heavy
- "SPECIAL": either bulky or heavy (but not both)
- "REJECTED": both bulky and heavy
"""

from typing import Union

Number = Union[int, float]


def _validate_non_negative_number(value: Number, name: str) -> None:
    if not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be an int or float, got {type(value).__name__}")
    if value < 0:
        raise ValueError(f"{name} must be non-negative, got {value}")


def sort(width: Number, height: Number, length: Number, mass: Number) -> str:
    """Return the stack name for a package.

    Rules:
    - Bulky if volume >= 1_000_000 cm^3 OR any dimension >= 150 cm
    - Heavy if mass >= 20 kg
    - REJECTED if bulky AND heavy
    - SPECIAL if bulky OR heavy (but not both)
    - STANDARD otherwise
    """
    _validate_non_negative_number(width, "width")
    _validate_non_negative_number(height, "height")
    _validate_non_negative_number(length, "length")
    _validate_non_negative_number(mass, "mass")

    volume = width * height * length
    is_bulky = volume >= 1_000_000 or max(width, height, length) >= 150
    is_heavy = mass >= 20

    # Ternary expression required by the prompt
    return (
        "REJECTED"
        if is_bulky and is_heavy
        else ("SPECIAL" if (is_bulky or is_heavy) else "STANDARD")
    )


