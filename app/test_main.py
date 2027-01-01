import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents, values",
    [
        pytest.param(1, [1, 0, 0, 0], id="test with 1 penny"),
        pytest.param(6, [1, 1, 0, 0], id="test with 1 penny and 1 nickel"),
        pytest.param(17,
                     [2, 1, 1, 0],
                     id="test with 2 penny + 1 nickel + 1 dime"
                     ),
        pytest.param(50, [0, 0, 0, 2], id="test with 2 quarters"),
        pytest.param(0, [0, 0, 0, 0], id="test with 0")
    ]
)
def test_get_coin_combination(cents: int, values: list[int]) -> None:
    assert get_coin_combination(cents) == values
