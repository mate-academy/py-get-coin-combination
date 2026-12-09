import pytest
from app import main


@pytest.mark.parametrize(
    "cents,result",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (6, [1, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (17, [2, 1, 1, 0]),
        (25, [0, 0, 0, 1]),
        (50, [0, 0, 0, 2])
    ]
)
def test_different_value(cents: int, result: list) -> None:
    assert main.get_coin_combination(cents) == result


@pytest.mark.parametrize(
    "cents",
    [
        (-1)
    ]
)
def test_negative_value(cents: int) -> None:
    with pytest.raises(ValueError):
        main.get_coin_combination(cents)


@pytest.mark.parametrize(
    "cents",
    [
        ("1"),
        ([])
    ]
)
def test_invalid_type_input(cents: object) -> None:
    with pytest.raises(TypeError):
        main.get_coin_combination(cents)
