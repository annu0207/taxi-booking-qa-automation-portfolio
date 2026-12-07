
#   import pytest

# """This module contains pytest fixtures for testing the taxi booking application."""
# @pytest.fixture
# def sample_booking():
#     """Prepare reusable taxi booking test data."""

#     booking = {
#         "booking_id": 1001,
#         "customer": "Olivia",
#         "pickup": "Oslo",
#         "destination": "Drammen",
#         "status": "PENDING"
#     }

#     return booking """
 

    
import pytest


@pytest.fixture
def sample_customer():
    return {
        "customer_id": 101,
        "name": "John",
        "phone": "12345678",
        "special_requests": "Wheelchair accessible"
    }


@pytest.fixture
def sample_driver():
    return {
        "driver_id": 501,
        "name": "Peter",
        "vehicle": "Toyota Prius",
        "vehiclepermit": "ABC123",
        "special_requests": "Wheelchair accessible",
        "available": True
    }