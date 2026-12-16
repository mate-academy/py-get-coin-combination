from app.main import get_coin_combination
import pytest


@pytest.mark.parametrize(
    "cents, result_coins",
    [
        pytest.param(0, [0, 0, 0, 0], id="test should result, "
                     "for value 0 cents"),
        pytest.param(1, [1, 0, 0, 0], id="test should result 1 penny, "
                     "for value 1 cent"),
        pytest.param(6, [1, 1, 0, 0], id="test should result 1 penn "
                     "and 1 nickel for value 6 cents"),
        pytest.param(17, [2, 1, 1, 0], id="test should result 2 penn, "
                     "1 nickel and 1 dime for value 17 cents"),
        pytest.param(50, [0, 0, 0, 2], id="test should result 2 quarters, "
                     "for value 50 cents"),
        pytest.param(991, [1, 1, 1, 39], id="test should result, "
                     "for value 991 cents"),
    ]
)
def test_main_equal(cents: int, result_coins: list) -> None:
    assert get_coin_combination(cents) == result_coins


@pytest.mark.parametrize(
    "cents, expected_error",
    [
        pytest.param(-1, ValueError, id="test should check, "
                     "input value negative"),
    ]
)
def test_get_coin_combination_raises_error(
    cents: int, expected_error: type[Exception]
) -> None:

    with pytest.raises(expected_error):
        get_coin_combination(cents)
