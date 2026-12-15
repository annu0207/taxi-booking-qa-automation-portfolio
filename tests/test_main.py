
from app.main import calculate_fare, create_booking


def test_calculate_fare():
    result = calculate_fare(10, 15)
    assert result == 275


def test_calculate_fare_default_price():
    result = calculate_fare(10, 0)
    assert result == 200


def test_create_booking():
    booking = create_booking(
        1001,
        "Olivia",
        "Oslo",
        "Drammen",
        42
    )

    assert booking["booking_id"] == 1001
    assert booking["customer_name"] == "Olivia"
    assert booking["pickup"] == "Oslo"
    assert booking["destination"] == "Drammen"
    assert booking["fare"] == 680
    assert booking["status"] == "PENDING"


def test_booking_is_dictionary():
    booking = create_booking(
        1002,
        "John",
        "Asker",
        "Oslo",
        20
    )

    assert isinstance(booking, dict)



def test_addition():
    result = 10 + 20
    assert result == 30


def test_subtraction():
    result = 20 - 10
    assert result == 10
def test_vat_calculation():
    price = 100
    vat_rate = 0.12
    vat_amount = price * vat_rate
    total_price = price + vat_amount
    assert vat_amount == 12.0
    assert total_price == 112.0
    