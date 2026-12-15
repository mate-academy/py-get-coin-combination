import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "coins,result",
    [
        (
            1,
            [1, 0, 0, 0],
        ),
        (
            6,
            [1, 1, 0, 0],
        ),
        (
            17,
            [2, 1, 1, 0],
        ),
        (
            50,
            [0, 0, 0, 2],
        ),
        (
            0,
            [0, 0, 0, 0],
        ),
        (
            5757,
            [2, 1, 0, 230],
        ),
    ],
)
def test_correcthness_of_the_convector(
    coins: int,
    result: list[int],
) -> None:
    assert get_coin_combination(coins) == result
