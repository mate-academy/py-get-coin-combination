from app.main import get_coin_combination


def test_should_return_zero_coins_for_zero_cents() -> None:
    assert get_coin_combination(0) == [0, 0, 0, 0]


def test_should_return_one_penny() -> None:
    assert get_coin_combination(1) == [1, 0, 0, 0]


def test_should_return_one_nickel_and_one_penny() -> None:
    assert get_coin_combination(6) == [1, 1, 0, 0]


def test_should_return_one_dime_one_nickel_and_two_pennies() -> None:
    assert get_coin_combination(17) == [2, 1, 1, 0]


def test_should_return_two_quarters() -> None:
    assert get_coin_combination(50) == [0, 0, 0, 2]


def test_should_return_one_quarter() -> None:
    assert get_coin_combination(25) == [0, 0, 0, 1]


def test_should_return_four_coins_for_fourteen_cents() -> None:
    assert get_coin_combination(14) == [4, 0, 1, 0]


def test_should_return_minimum_number_of_coins() -> None:
    assert get_coin_combination(99) == [4, 0, 2, 3]
