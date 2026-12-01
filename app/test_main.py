import pytest

from app import main


@pytest.mark.parametrize(
    "cents, expected",
    [
        pytest.param(0, [0, 0, 0, 0], id="zero cents"),
        pytest.param(1, [1, 0, 0, 0], id="one penny"),
        pytest.param(5, [0, 1, 0, 0], id="one nickel"),
        pytest.param(10, [0, 0, 1, 0], id="one dime"),
        pytest.param(25, [0, 0, 0, 1], id="one quarter"),
        pytest.param(6, [1, 1, 0, 0], id="penny and nickel"),
        pytest.param(17, [2, 1, 1, 0], id="pennies, nickel and dime"),
        pytest.param(41, [1, 1, 1, 1], id="one coin of each type"),
        pytest.param(50, [0, 0, 0, 2], id="two quarters"),
    ],
)
def test_get_coin_combination(cents: int, expected: list) -> None:
    assert main.get_coin_combination(cents) == expected
