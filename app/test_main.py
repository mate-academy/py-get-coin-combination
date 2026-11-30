import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents,coins",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (4, [4, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (9, [4, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (24, [4, 0, 2, 0]),
        (25, [0, 0, 0, 1]),
    ],
    ids=[
        "0 cents should give no coins",
        "1 cent should give 1 penny",
        "4 cents should give only pennies",
        "5 cents should give 1 nickel",
        "9 cents should give 4 pennies and 1 nickel",
        "10 cents should give 1 dime",
        "24 cents should give 4 pennies and 2 dimes",
        "25 cents should give 1 quarter",
    ],
)
def test_should_use_the_largest_coin_at_each_boundary(
        cents: int,
        coins: list
) -> None:
    assert get_coin_combination(cents) == coins


@pytest.mark.parametrize(
    "cents,coins",
    [
        (6, [1, 1, 0, 0]),
        (17, [2, 1, 1, 0]),
        (41, [1, 1, 1, 1]),
        (50, [0, 0, 0, 2]),
        (99, [4, 0, 2, 3]),
    ],
    ids=[
        "6 cents should give 1 penny and 1 nickel",
        "17 cents should give 2 pennies, 1 nickel and 1 dime",
        "41 cents should give one coin of each type",
        "50 cents should give 2 quarters",
        "99 cents should give 4 pennies, 2 dimes and 3 quarters",
    ],
)
def test_should_combine_different_coins(cents: int, coins: list) -> None:
    assert get_coin_combination(cents) == coins
