from app import main
import pytest


@pytest.mark.parametrize(
    "cents, expected",
    [
        (1, [1, 0, 0, 0]),
        (6, [1, 1, 0, 0]),
        (17, [2, 1, 1, 0]),
        (50, [0, 0, 0, 2]),
        (0, [0, 0, 0, 0]),
        (4, [4, 0, 0, 0]),
        (5, [0, 1, 0, 0]),
        (9, [4, 1, 0, 0]),
        (10, [0, 0, 1, 0]),
        (24, [4, 0, 2, 0]),
        (25, [0, 0, 0, 1]),
        (41, [1, 1, 1, 1]),
        (1000, [0, 0, 0, 40]),
    ]
)
def test_should_return_list_of_coins_converted_from_cents(cents: int,
                                                          expected: list
                                                          ) -> None:
    assert main.get_coin_combination(cents) == expected


def test_should_raise_type_error_when_cents_passed_a_string() -> None:
    with pytest.raises(TypeError):
        main.get_coin_combination("123")
