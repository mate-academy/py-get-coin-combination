from app.main import get_coin_combination

import pytest


@pytest.mark.parametrize(
    [
        pytest.param(1, [1, 0, 0, 0], id="penny"),
        pytest.param(6, [1, 1, 0, 0], id="penny + 1 nickel"),
        pytest.param(17, [2, 1, 1, 0], id="2 pennies + 1 nickel + 1 dime"),
        pytest.param(50, [0, 0, 0, 2], id="2 quarters"),

    ],
)
def get_coin_combination(
    cents: int,
) -> None:
    assert get_coin_combination(cents) == expected


# @pytest.mark.parametrize(
#     "cat_age, dog_age",
#     [
#         pytest.param(-1, 5, id="negative_cat"),
#         pytest.param(5, -1, id="negative_dog"),
#         pytest.param(-1, -1, id="both_negative"),
#     ],
# )
# def test_should_raise_value_error_when_age_is_negative(
#     cat_age: int,
#     dog_age: int,
# ) -> None:
#     with pytest.raises(ValueError):
#         get_human_age(cat_age, dog_age)


# @pytest.mark.parametrize(
#     "cat_age, dog_age",
#     [
#         pytest.param("5", 5, id="string_cat"),
#         pytest.param(5, "5", id="string_dog"),
#         pytest.param(5.5, 5, id="float_cat"),
#         pytest.param(5, None, id="none_dog"),
#         pytest.param([5], 5, id="list_cat"),
#     ],
# )
# def test_should_raise_type_error_when_age_is_not_integer(
#     cat_age: object,
#     dog_age: object,
# ) -> None:
#     with pytest.raises(TypeError):
#         get_human_age(cat_age, dog_age)
