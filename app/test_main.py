import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize("cents, expected", [
    (0, [0, 0, 0, 0]),
    (1, [1, 0, 0, 0]),
    (6, [1, 1, 0, 0]),
    (17, [2, 1, 1, 0]),
    (50, [0, 0, 0, 2]),
    (2.5, [2.0, 0.0, 0.0, 0.0]),
    (-1, [4, 0, 2, -1])
], ids=[
    "zero_cents_are_0_coins",
    "one_cent_is_1_penny",
    "six_cents_are_1_penny_and_1_nickel",
    "seventeen_cents_are_2_pennies_and_1_nickel_and_1_dime",
    "fifty_cents_are_2_quarters",
    "float_cents_are_2_pennies",
    "negative_cent_is_4_pennies_and_2_nickels_and_1_quarter"
])
def test_get_coin_combination(cents: int, expected: list[int]) -> None:
    assert get_coin_combination(cents) == expected


@pytest.mark.parametrize("cents", [
    "1",
    None
], ids=[
    "cents_as_string_raises_type_error",
    "cents_as_none_raises_type_error"
])
def test_gcc_rejects_incorrect_types(cents: int | str | None) -> None:
    with pytest.raises(TypeError):
        get_coin_combination(cents)
