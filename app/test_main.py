import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents,expected",
    [
        pytest.param(0, [0, 0, 0, 0], id="zero cents"),
        pytest.param(1, [1, 0, 0, 0], id="one penny"),
        pytest.param(4, [4, 0, 0, 0], id="max pennies before nickel"),
        pytest.param(5, [0, 1, 0, 0], id="exactly one nickel"),
        pytest.param(6, [1, 1, 0, 0], id="penny and nickel"),
        pytest.param(9, [4, 1, 0, 0], id="max amount before dime"),
        pytest.param(10, [0, 0, 1, 0], id="exactly one dime"),
        pytest.param(17, [2, 1, 1, 0], id="pennies, nickel and dime"),
        pytest.param(20, [0, 0, 2, 0], id="two dimes"),
        pytest.param(24, [4, 0, 2, 0], id="max amount before quarter"),
        pytest.param(25, [0, 0, 0, 1], id="exactly one quarter"),
        pytest.param(41, [1, 1, 1, 1], id="one coin of each type"),
        pytest.param(50, [0, 0, 0, 2], id="two quarters"),
        pytest.param(99, [4, 0, 2, 3], id="max amount before dollar"),
    ],
)
def test_get_coin_combination(cents: int, expected: list) -> None:
    assert get_coin_combination(cents) == expected
