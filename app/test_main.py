import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents",
    [0, 1, 2]
)
def test_pennies(
    cents: int
) -> None:
    assert (
        get_coin_combination(cents)[0] == cents
    )


@pytest.mark.parametrize(
    "cents",
    [4, 5, 6]
)
def test_nickels(
    cents: int
) -> None:
    assert (
        get_coin_combination(cents)[1] == cents // 5
    )


@pytest.mark.parametrize(
    "cents",
    [9, 10, 11, 19, 20, 21]
)
def test_dimmes(
    cents: int
) -> None:
    assert (
        get_coin_combination(cents)[2] == cents // 10
    )


@pytest.mark.parametrize(
    "cents",
    [24, 25, 26, 49, 50, 51, 999, 1000, 1001]
)
def test_quarters(
    cents: int
) -> None:
    assert (
        get_coin_combination(cents)[3] == cents // 25
    )


@pytest.mark.parametrize(
    "cents, expected",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (25, [0, 0, 0, 1])
    ]
)
def test_only_one_coin(
        cents: int,
        expected: list[int]
) -> None:
    assert (
        get_coin_combination(cents) == expected
    )


@pytest.mark.parametrize(
    "cents, expected",
    [
        (4, [4, 0, 0, 0]),
        (9, [4, 1, 0, 0]),
        (24, [4, 0, 2, 0]),
        (49, [4, 0, 2, 1]),
        (108, [3, 1, 0, 4]),
        (265, [0, 1, 1, 10]),
        (581, [1, 1, 0, 23])
    ]
)
def test_coin_distribution(
        cents: int,
        expected: list[int]
) -> None:
    assert (
        get_coin_combination(cents) == expected
    )


@pytest.mark.parametrize(
    "cents",
    [0, 1, 4, 5, 6, 9, 10, 11, 24, 25, 26, 108, 265, 581]
)
def test_total(
        cents: int
) -> None:
    combination = get_coin_combination(cents)
    assert (
        combination[0]
        + combination[1] * 5
        + combination[2] * 10
        + combination[3] * 25 == cents
    )
