import pytest

from app import main

COIN_VALUES = [1, 5, 10, 25]


@pytest.mark.parametrize(
    "cents, expected",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (4, [4, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (6, [1, 1, 0, 0]),
        (9, [4, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (14, [4, 0, 1, 0]),
        (15, [0, 1, 1, 0]),
        (17, [2, 1, 1, 0]),
        (19, [4, 1, 1, 0]),
        (20, [0, 0, 2, 0]),
        (24, [4, 0, 2, 0]),
        (25, [0, 0, 0, 1]),
        (30, [0, 1, 0, 1]),
        (35, [0, 0, 1, 1]),
        (49, [4, 0, 2, 1]),
        (50, [0, 0, 0, 2]),
        (99, [4, 0, 2, 3]),
        (100, [0, 0, 0, 4]),
    ],
)
def test_should_return_smallest_number_of_coins(
    cents: int,
    expected: list[int],
) -> None:
    assert main.get_coin_combination(cents) == expected


@pytest.mark.parametrize("cents", [0, 1, 5, 17, 24, 25, 49, 99, 100, 137])
def test_coins_should_sum_up_to_given_amount(cents: int) -> None:
    coins = main.get_coin_combination(cents)
    total = sum(count * value for count, value in zip(coins, COIN_VALUES))
    assert total == cents


@pytest.mark.parametrize("cents", [4, 9, 14, 24, 49, 99, 137])
def test_should_not_use_more_small_coins_than_needed(cents: int) -> None:
    pennies, nickels, dimes, _ = main.get_coin_combination(cents)
    assert pennies <= 4
    assert nickels <= 1
    assert dimes <= 2


@pytest.mark.parametrize("cents", [0, 1, 25, 137])
def test_should_return_list_of_four_elements(cents: int) -> None:
    result = main.get_coin_combination(cents)
    assert isinstance(result, list)
    assert len(result) == 4
