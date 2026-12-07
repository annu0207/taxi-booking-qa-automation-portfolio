# import pytest


# @pytest.mark.parametrize(
#     "distance, price, expected",
#     [
#         (10.5, 15, 150),
#         (20, 15, 300),
#         (5, 20, 100),
#         (0, 15, 0),
#         (42, 15, 630),
#     ]
# )
# def test_calculate_fare(distance, price, expected):
#     actual = distance * price

    # assert actual == expected


import pytest
from app.main import calculate_fare


@pytest.mark.parametrize(
    "distance, time, expected",
    [
        (10, 20, 300),
        (20, 30, 500),
        (5, 10, 175),
        (0, 0, 50),

        # Decimal distance tests
        (2.5, 10, 137.5),
        (1.5, 5, 97.5),
        (0.5, 2, 67.5),
    ],
    ids=[
        "standard_trip",
        "long_trip",
        "short_trip",
        "zero_distance",
        "decimal_distance_2_5",
        "decimal_distance_1_5",
        "decimal_distance_0_5",
    ]
)
def test_calculate_fare(distance, time, expected):

    actual = calculate_fare(distance, time)

    assert actual == pytest.approx(expected)


