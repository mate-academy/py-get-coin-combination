import pytest
from app import main


@pytest.mark.parametrize(
    "cents,expected",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (6, [1, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (11, [1, 0, 1, 0]),
        (24, [4, 0, 2, 0]),
        (25, [0, 0, 0, 1]),
        (26, [1, 0, 0, 1]),
        (30, [0, 1, 0, 1]),
        (35, [0, 0, 1, 1]),
        (36, [1, 0, 1, 1]),
        (40, [0, 1, 1, 1]),
        (41, [1, 1, 1, 1]),
        (49, [4, 0, 2, 1]),
        (87, [2, 0, 1, 3]),
    ],
)
def test_should_return_minimal_coin_combination(
    cents: int, expected: list
) -> None:
    assert main.get_coin_combination(cents) == expected


@pytest.mark.parametrize(
    "cents,expected_count",
    [
        (0, 0),
        (1, 1),
        (5, 1),
        (6, 2),
        (10, 1),
        (11, 2),
        (24, 6),
        (25, 1),
        (26, 2),
        (30, 2),
        (35, 2),
        (36, 3),
        (40, 3),
        (41, 4),
        (49, 7),
        (87, 6),
    ],
)
def test_should_return_minimal_number_of_coins(
    cents: int, expected_count: list
) -> None:
    assert sum(main.get_coin_combination(cents)) == expected_count
