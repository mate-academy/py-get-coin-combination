import pytest

from app.main import get_coin_combination


@pytest.mark.parametrize(
    "cents,expected_coins",
    [
        pytest.param(0, [0, 0, 0, 0], id="zero_cents_returns_all_zeros"),
        pytest.param(1, [1, 0, 0, 0], id="single_penny"),
        pytest.param(4, [4, 0, 0, 0], id="four_pennies_before_nickel"),
        pytest.param(5, [0, 1, 0, 0], id="single_nickel"),
        pytest.param(6, [1, 1, 0, 0], id="penny_and_nickel"),
        pytest.param(10, [0, 0, 1, 0], id="single_dime"),
        pytest.param(17, [2, 1, 1, 0], id="pennies_nickel_and_dime"),
        pytest.param(25, [0, 0, 0, 1], id="single_quarter"),
        pytest.param(41, [1, 1, 1, 1], id="all_four_coin_types"),
        pytest.param(50, [0, 0, 0, 2], id="two_quarters"),
        pytest.param(99, [4, 0, 2, 3], id="large_amount_combination"),
    ],
)
def test_get_coin_combination(
    cents: int,
    expected_coins: list[int],
) -> None:
    assert get_coin_combination(cents) == expected_coins
