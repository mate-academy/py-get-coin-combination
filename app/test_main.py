from app.main import get_coin_combination

import pytest


@pytest.mark.parametrize(
    "cents, expected",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (2, [2, 0, 0, 0]),
        (4, [4, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (6, [1, 1, 0, 0]),
        (9, [4, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (11, [1, 0, 1, 0]),
        (24, [4, 0, 2, 0]),
        (25, [0, 0, 0, 1]),
        (26, [1, 0, 0, 1]),
        (27, [2, 0, 0, 1]),
        (28, [3, 0, 0, 1]),
        (29, [4, 0, 0, 1]),
        (30, [0, 1, 0, 1]),
        (31, [1, 1, 0, 1]),
        (32, [2, 1, 0, 1]),
        (33, [3, 1, 0, 1]),
        (34, [4, 1, 0, 1]),
        (35, [0, 0, 1, 1]),
        (36, [1, 0, 1, 1]),
    ]
)
def test_get_coin_combination(cents: int, expected: list) -> None:
    assert get_coin_combination(cents) == expected
