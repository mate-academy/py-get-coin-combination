import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents,coins",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (4, [4, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (6, [1, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (17, [2, 1, 1, 0]),
        (24, [4, 0, 2, 0]),
        (25, [0, 0, 0, 1]),
        (41, [1, 1, 1, 1]),
        (50, [0, 0, 0, 2]),
        (1000, [0, 0, 0, 40]),
    ],
    ids=[
        "zero cents need no coins",
        "1 cent is 1 penny",
        "4 cents are still only pennies",
        "5 cents are 1 nickel",
        "6 cents are 1 penny and 1 nickel",
        "10 cents are 1 dime",
        "17 cents are 2 pennies, 1 nickel and 1 dime",
        "24 cents are 4 pennies and 2 dimes",
        "25 cents are 1 quarter",
        "41 cents use one coin of every type",
        "50 cents are 2 quarters",
        "large amount uses only quarters",
    ]
)
def test_should_return_smallest_coin_combination(
        cents: int,
        coins: list
) -> None:
    assert get_coin_combination(cents) == coins
