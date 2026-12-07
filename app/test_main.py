import pytest
from app.main import get_coin_combination


@pytest.mark.parametrize(
    "amount, expected",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (25, [0, 0, 0, 1]),
        (200, [0, 0, 0, 8]),
        (266, [1, 1, 1, 10]),
        (40, [0, 1, 1, 1]),
        (16, [1, 1, 1, 0]),
        (50, [0, 0, 0, 2]),
        (17, [2, 1, 1, 0]),
        (31, [1, 1, 0, 1]),
        (36, [1, 0, 1, 1]),
        (35, [0, 0, 1, 1]),
        (30, [0, 1, 0, 1]),
        (15, [0, 1, 1, 0]),
        (26, [1, 0, 0, 1]),
        (11, [1, 0, 1, 0]),
        (6, [1, 1, 0, 0]),
        (41, [1, 1, 1, 1]),
    ]
)
def test_coin_combos(amount: int, expected: list[int]) -> None:
    assert get_coin_combination(amount) == expected
