from app.main import get_coin_combination
import pytest


# test 1
@pytest.mark.parametrize(
    "cents, expected",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (4, [4, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (24, [4, 0, 2, 0]),
        (25, [0, 0, 0, 1]),
        (26, [1, 0, 0, 1]),
        (41, [1, 1, 1, 1]),
        (100, [0, 0, 0, 4]),
        (87, [2, 0, 1, 3])
    ],
    ids=["zero_amount",
         "smallest_coin",
         "less_then_five",
         "five_equal_cents",
         "equal_ten_cents",
         "less_then_twenty_five_cents",
         "equal_twenty_five_cents",
         "more_then_twenty_five",
         "all_coins",
         "several_identical_coins",
         "combination_with_minimum_coins",
         ],
)
def test_should_return_correct_coin_combination(
        cents: int,
        expected: list
) -> None:
    assert get_coin_combination(cents) == expected


# test 2
@pytest.fixture
def coin_values() -> list:
    return [1, 5, 10, 25]


def test_total_coin_value_should_equal_cents(coin_values: list) -> None:
    cents = 87
    result = get_coin_combination(cents)
    total = 0
    for value, count in zip(coin_values, result):
        total += value * count
    assert total == cents


# test 3
def test_length1_of_list() -> None:
    length1 = get_coin_combination(50)
    assert len(length1) == 4


# test 4
def test_should_return_list() -> None:
    combination = get_coin_combination(30)
    assert isinstance(combination, list)
