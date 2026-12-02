import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents, expected",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (6, [1, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (17, [2, 1, 1, 0]),
        (25, [0, 0, 0, 1]),
        (50, [0, 0, 0, 2]),
        (100, [0, 0, 0, 4]),
    ],
)
def test_examples_and_single_coin_boundaries(
    cents: int, expected: list[int]
) -> None:
    assert get_coin_combination(cents) == expected


@pytest.mark.parametrize(
    "cents",
    [
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
        24, 25, 26, 49, 50, 99, 100, 101, 123, 999,
    ],
)
def test_result_has_exactly_four_elements(cents: int) -> None:
    result = get_coin_combination(cents)
    assert isinstance(result, list)
    assert len(result) == 4


@pytest.mark.parametrize(
    "cents",
    [
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
        17, 24, 25, 26, 49, 50, 99, 100, 123, 999,
    ],
)
def test_sum_of_coins_equals_cents(cents: int) -> None:
    pennies, nickels, dimes, quarters = get_coin_combination(cents)
    total = pennies * 1 + nickels * 5 + dimes * 10 + quarters * 25
    assert total == cents


@pytest.mark.parametrize(
    "cents",
    [
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
        17, 24, 25, 26, 49, 50, 99, 100, 123, 999,
    ],
)
def test_every_element_is_a_non_negative_int(cents: int) -> None:
    result = get_coin_combination(cents)
    for coin in result:
        assert isinstance(coin, int), f"Coin {coin!r} is not an int"
        assert coin >= 0, f"Coin {coin!r} is negative"


def test_greedy_coin_selection_for_99_cents() -> None:
    # 99 = 3 * 25 + 2 * 10 + 0 * 5 + 4 * 1
    assert get_coin_combination(99) == [4, 0, 2, 3]


def test_greedy_coin_selection_for_123_cents() -> None:
    # 123 = 4 * 25 + 2 * 10 + 0 * 5 + 3 * 1
    assert get_coin_combination(123) == [3, 0, 2, 4]


def test_large_amount_uses_only_quarters() -> None:
    assert get_coin_combination(1000) == [0, 0, 0, 40]


def test_no_pennies_when_amount_divisible_by_5() -> None:
    for cents in [5, 10, 15, 20, 25, 30, 50, 75, 100]:
        pennies = get_coin_combination(cents)[0]
        assert pennies == 0, f"Expected 0 pennies for {cents} cents"


def test_zero_cents_returns_all_zeros() -> None:
    assert get_coin_combination(0) == [0, 0, 0, 0]
