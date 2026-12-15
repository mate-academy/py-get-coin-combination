from typing import Any

import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents,expected",
    [
        (1, [1, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (6, [1, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (17, [2, 1, 1, 0]),
        (25, [0, 0, 0, 1]),
        (36, [1, 0, 1, 1]),
        (41, [1, 1, 1, 1]),
        (50, [0, 0, 0, 2]),
        (56, [1, 1, 0, 2]),
        (0, [0, 0, 0, 0]),
    ],
    ids=[
        "1 penny",
        "1 nickel",
        "1 penny + 1 nickel",
        "1 dime",
        "2 pennies + 1 nickel + 1 dime",
        "1 quarter",
        "1 penny + 1 dime + 1 quarter",
        "1 penny + 1 nickel + 1 dime + 1 quarter",
        "2 quarters",
        "1 penny + 1 nickel + 2 quarter",
        "zero cents",
    ]
)
def test_should_return_correct_coin_combination(
        cents: int,
        expected: list
) -> None:
    assert get_coin_combination(cents) == expected


@pytest.mark.parametrize(
    "cents,expected_error",
    [
        ("2", TypeError),
        (1.5, TypeError),
        (None, TypeError),
        ([], TypeError),
        (-1, ValueError),
    ],
    ids=[
        "string input",
        "float input",
        "None input",
        "empty list",
        "negative int",
    ]
)
def test_should_raise_error_for_invalid_cents(
        cents: Any,
        expected_error: type[Exception]
) -> None:
    with pytest.raises(expected_error):
        get_coin_combination(cents)
