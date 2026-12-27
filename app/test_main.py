import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize("cents, expected", [
    (0, [0, 0, 0, 0]),
    (1, [1, 0, 0, 0]),
    (6, [1, 1, 0, 0]),
    (17, [2, 1, 1, 0]),
    (50, [0, 0, 0, 2])
], ids=[
    "zero_cents_are_0_coins",
    "one_cent_is_1_penny",
    "six_cents_are_1_penny_and_1_nickel",
    "seventeen_cents_are_2_pennies_and_1_nickel_and_1_dime",
    "fifty_cents_are_2_quarters"
])
def test_get_coin_combination(cents: int, expected: list[int]) -> None:
    assert get_coin_combination(cents) == expected


@pytest.mark.parametrize("cents", [
    "1",
    None,
    2.5
], ids=[
    "cents_as_string_raises_type_error",
    "cents_as_none_raises_type_error",
    "cents_as_float_raises_type_error",
])
def test_gcc_rejects_incorrect_types(cents: int | str | None) -> None:
    with pytest.raises(TypeError):
        get_coin_combination(cents)


@pytest.mark.parametrize("cents", [
    -1
], ids=[
    "negative_cents_raises_value_error"
])
def test_gcc_rejects_negative_cents(cents: int) -> None:
    with pytest.raises(ValueError):
        get_coin_combination(cents)
