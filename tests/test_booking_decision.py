import pytest
from app.main import confirm_booking

@pytest.mark.parametrize(
    "customer, driver, payment, expected",
    [
        (True, True, False, "CONFIRMED"),  # TC01
        (True, True, True, "REJECTED"),    # TC02
        (True, False, False, "REJECTED"),  # TC03
        (True, False, True, "REJECTED"),   # TC04
        (False, True, False, "REJECTED"),  # TC05
        (False, True, True, "REJECTED"),   # TC06
        (False, False, False, "REJECTED"), # TC07
        (False, False, True, "REJECTED"),  # TC08
    ],
    ids=[
    "TC001_successful_booking",
    "TC002_pending_payment",
    "TC003_driver_unavailable",
    "TC004_driver_unavailable_payment_pending",
    "TC005_unregistered_customer",
    "TC006_unregistered_customer_payment_pending",
    "TC007_unregistered_customer_driver_unavailable",
    "TC008_all_conditions_negative",
    ],
)
def test_booking_decision(customer, driver, payment, expected):
    actual = confirm_booking(customer, driver, payment)
    assert actual == expected
