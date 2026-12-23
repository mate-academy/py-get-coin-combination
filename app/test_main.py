import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents,expected",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (2, [2, 0, 0, 0]),
        (4, [4, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (6, [1, 1, 0, 0]),
        (9, [4, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (17, [2, 1, 1, 0]),
        (24, [4, 0, 2, 0]),
        (25, [0, 0, 0, 1]),
        (26, [1, 0, 0, 1]),
        (30, [0, 1, 0, 1]),
        (49, [4, 0, 2, 1]),
        (50, [0, 0, 0, 2]),
        (99, [4, 0, 2, 3]),
        (100, [0, 0, 0, 4]),
    ],
)
def test_get_coin_combination(cents: int, expected: list) -> None:
    assert get_coin_combination(cents) == expected


@pytest.mark.parametrize(
    "cents",
    [0, 1, 5, 10, 25, 50, 99, 100],
)
def test_coin_values_sum_to_original_amount(cents: int) -> None:
    coins = get_coin_combination(cents)

    total = (
        coins[0]
        + coins[1] * 5
        + coins[2] * 10
        + coins[3] * 25
    )

    assert total == cents


@pytest.mark.parametrize(
    "cents,expected",
    [
        (4, 4),
        (6, 2),
        (17, 4),
        (50, 2),
        (99, 9),
        (100, 4),
    ],
)
def test_get_smallest_number_of_coins(
    cents: int,
    expected: int
) -> None:
    coins = get_coin_combination(cents)

    assert sum(coins) == expected
