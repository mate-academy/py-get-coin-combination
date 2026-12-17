from app.main import get_coin_combination
import pytest


@pytest.mark.parametrize(
    "cents, expected",
    [
        (0, [0, 0, 0 , 0]),
        (7, [2, 1, 0, 0]),
        (17, [2, 1, 1, 0]),
        (67, [2, 1, 1, 2]),
        (1, [1, 0, 0, 0]),
        (47, [2, 0, 2, 1]),
        (99, [4, 0, 2, 3]),
    ],
)
def test_convert_coins(
        cents: int,
        expected: list[int],
) -> None:
    assert get_coin_combination(cents) == expected
