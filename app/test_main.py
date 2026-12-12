import pytest

import app.main as main_module


@pytest.mark.parametrize(
    "coins, expected",
    [
        pytest.param(
            0,
            [0, 0, 0, 0],
            id="zero cents",
        ),
        pytest.param(
            1,
            [1, 0, 0, 0],
            id="one penny",
        ),
        pytest.param(
            5,
            [0, 1, 0, 0],
            id="one nickel",
        ),
        pytest.param(
            10,
            [0, 0, 1, 0],
            id="one dime",
        ),
        pytest.param(
            25,
            [0, 0, 0, 1],
            id="one quarter",
        ),
        pytest.param(
            6,
            [1, 1, 0, 0],
            id="penny and nickel",
        ),
        pytest.param(
            15,
            [0, 1, 1, 0],
            id="nickel and dime",
        ),
        pytest.param(
            17,
            [2, 1, 1, 0],
            id="multiple coins",
        ),
        pytest.param(
            24,
            [4, 0, 2, 0],
            id="before quarter",
        ),
        pytest.param(
            26,
            [1, 0, 0, 1],
            id="after quarter",
        ),
        pytest.param(
            50,
            [0, 0, 0, 2],
            id="two quarters",
        ),
        pytest.param(
            100,
            [0, 0, 0, 4],
            id="large amount",
        )
    ]
)
def test_get_coins_combination(coins: int, expected: list[int]) -> None:
    assert main_module.get_coin_combination(coins) == expected
