import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents, expected",
    [
        (1, [1, 0, 0, 0]),
        (6, [1, 1, 0, 0]),
        (17, [2, 1, 1, 0]),
        (50, [0, 0, 0, 2]),
    ],
)
def test_should_return_combination_from_task_examples(
    cents: int,
    expected: list,
) -> None:
    assert get_coin_combination(cents) == expected


def test_should_return_zeros_when_cents_is_zero() -> None:
    assert get_coin_combination(0) == [0, 0, 0, 0]


@pytest.mark.parametrize(
    "cents, expected",
    [
        (4, [4, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (9, [4, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (24, [4, 0, 2, 0]),
        (25, [0, 0, 0, 1]),
        (30, [0, 1, 0, 1]),
        (99, [4, 0, 2, 3]),
    ],
)
def test_should_use_next_coin_when_cents_reach_its_value(
    cents: int,
    expected: list,
) -> None:
    assert get_coin_combination(cents) == expected


@pytest.mark.parametrize("cents", [1, 17, 24, 99, 1234])
def test_should_return_coins_with_the_same_total_amount(cents: int) -> None:
    pennies, nickels, dimes, quarters = get_coin_combination(cents)

    assert pennies + nickels * 5 + dimes * 10 + quarters * 25 == cents


@pytest.mark.parametrize("cents", range(100))
def test_should_use_smallest_number_of_coins(cents: int) -> None:
    pennies, nickels, dimes, _ = get_coin_combination(cents)

    assert pennies < 5
    assert nickels < 2
    assert dimes < 3
    assert not (nickels == 1 and dimes == 2 and pennies >= 0 and cents % 25 >= 25)


@pytest.mark.parametrize(
    "cents, expected",
    [
        (10 ** 6, [0, 0, 0, 40000]),
        (10 ** 6 + 99, [4, 0, 2, 40003]),
    ],
)
def test_should_return_combination_for_very_large_amounts(
    cents: int,
    expected: list,
) -> None:
    assert get_coin_combination(cents) == expected


@pytest.mark.parametrize("cents", [-1, -5, -25, -100])
def test_should_not_return_valid_combination_when_cents_is_negative(
    cents: int,
) -> None:
    assert any(coins < 0 for coins in get_coin_combination(cents))


@pytest.mark.parametrize("cents", ["10", None, [10]])
def test_should_raise_type_error_when_cents_has_incorrect_type(
    cents: object,
) -> None:
    with pytest.raises(TypeError):
        get_coin_combination(cents)
