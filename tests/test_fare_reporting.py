
import pytest

from app.main import calculate_fare


@pytest.mark.parametrize(
    "test_id, distance, price, expected_fare",
    [
    ("TC001", 10.5, 15, 207.5),
    ("TC002", 20, 15, 350),
    ("TC003", 5, 20, 150),
    ("TC004", 0, 15, 50),
    ("TC005", 42, 15, 680),
],
    ids=[
        "standard_trip",
        "long_trip",
        "higher_price",
        "zero_distance",
        "oslo_drammen_trip",
    ]
)
def test_calculate_fare_reporting(
    test_id, distance, price, expected_fare
):

    # Execute the application function
    
    actual_fare = calculate_fare(
    distance,
    time_minutes=0,
    price_per_km=price
)
    # Display test execution details
    print("\n" + "=" * 45)
    print(f"TEST CASE ID : {test_id}")
    print(f"DISTANCE     : {distance} km")
    print(f"PRICE/KM     : {price} NOK")
    print(f"EXPECTED     : {expected_fare} NOK")
    print(f"ACTUAL       : {actual_fare} NOK")

    # Compare expected and actual results
    assert actual_fare == expected_fare, (
        f"{test_id} FAILED: "
        f"Expected {expected_fare}, but got {actual_fare}"
    )

    print("RESULT       : PASSED")
    print("=" * 45)
