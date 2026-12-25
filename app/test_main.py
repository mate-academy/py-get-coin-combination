import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents,coins",
    [
        pytest.param(0, [0, 0, 0, 0], id="no coins for zero cents"),
        pytest.param(1, [1, 0, 0, 0], id="one penny"),
        pytest.param(4, [4, 0, 0, 0], id="only pennies below a nickel"),
        pytest.param(5, [0, 1, 0, 0], id="nickel instead of five pennies"),
        pytest.param(6, [1, 1, 0, 0], id="penny and nickel"),
        pytest.param(10, [0, 0, 1, 0], id="dime instead of two nickels"),
        pytest.param(17, [2, 1, 1, 0], id="pennies, nickel and dime"),
        pytest.param(25, [0, 0, 0, 1], id="quarter instead of smaller coins"),
        pytest.param(41, [1, 1, 1, 1], id="all types of coins"),
        pytest.param(50, [0, 0, 0, 2], id="two quarters"),
        pytest.param(99, [4, 0, 2, 3], id="several coins of different types"),
    ]
)
def test_should_return_smallest_number_of_coins(
        cents: int,
        coins: list
) -> None:
    assert get_coin_combination(cents) == coins
