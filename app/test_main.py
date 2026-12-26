import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents,expected",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (25, [0, 0, 0, 1]),
        (41, [1, 1, 1, 1]),
        (99, [4, 0, 2, 3]),
        (100, [0, 0, 0, 4]),
        (167, [2, 1, 1, 6]),
    ],
)
def test_get_coin_combination(cents: int, expected: list) -> None:
    result = get_coin_combination(cents)
    assert result == expected
    assert sum(
        count * coin
        for count, coin in zip(result, [1, 5, 10, 25])
    ) == cents
