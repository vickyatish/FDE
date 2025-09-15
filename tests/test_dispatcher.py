import math
import pytest

from robot_sorter.dispatcher import sort


@pytest.mark.parametrize(
    "width,height,length,mass,expected",
    [
        # STANDARD: below both thresholds
        (10, 10, 10, 1, "STANDARD"),
        (100, 100, 99, 19.9, "STANDARD"),  # Volume = 990,000 cm³ < 1,000,000, mass < 20
        (149.9, 149.9, 149.9, 19.9, "SPECIAL"),  # Volume = 3,368,254 cm³ > 1,000,000
        # Bulky via volume threshold exactly
        (100, 100, 100, 0, "SPECIAL"),
        # Bulky via dimension threshold exactly
        (150, 10, 10, 0, "SPECIAL"),
        (10, 150, 10, 0, "SPECIAL"),
        (10, 10, 150, 0, "SPECIAL"),
        # Heavy exactly
        (1, 1, 1, 20, "SPECIAL"),
        # REJECTED when both heavy and bulky (by volume)
        (100, 100, 100, 20, "REJECTED"),
        # REJECTED when both heavy and bulky (by dimension)
        (150, 1, 1, 20, "REJECTED"),
        # Edge: zero values
        (0, 0, 0, 0, "STANDARD"),
        # Large but not bulky due to volume < 1_000_000 and dims < 150
        (120, 120, 68, 5, "STANDARD"),  # 979,200 cm^3
    ],
)
def test_sort_cases(width, height, length, mass, expected):
    assert sort(width, height, length, mass) == expected


@pytest.mark.parametrize(
    "width,height,length,mass",
    [
        (None, 1, 1, 1),
        (1, "a", 1, 1),
        (1, 1, [], 1),
        (1, 1, 1, object()),
    ],
)
def test_sort_type_validation(width, height, length, mass):
    with pytest.raises(TypeError):
        sort(width, height, length, mass)


@pytest.mark.parametrize(
    "width,height,length,mass",
    [
        (-1, 1, 1, 1),
        (1, -1, 1, 1),
        (1, 1, -1, 1),
        (1, 1, 1, -0.1),
    ],
)
def test_sort_value_validation(width, height, length, mass):
    with pytest.raises(ValueError):
        sort(width, height, length, mass)


