import pytest
from app.main import update_booking_status
def test_pending_to_confirmed():
    actual = update_booking_status("PENDING", "CONFIRMED")
    assert actual == "CONFIRMED"
def test_pending_to_cancelled():
    actual = update_booking_status("PENDING", "CANCELLED")
    assert actual == "CANCELLED"    
def test_confirmed_to_cancelled():
    actual = update_booking_status("CONFIRMED", "CANCELLED")
    assert actual == "CANCELLED"  # Status should remain CANCELLED
def test_confirmed_to_in_progress():
    actual = update_booking_status("CONFIRMED", "IN_PROGRESS")
    assert actual == "IN_PROGRESS"  # Status should remain IN_PROGRESS
def test_in_progress_to_completed():
    actual = update_booking_status("IN_PROGRESS", "COMPLETED")
    assert actual == "COMPLETED"  # Status should remain COMPLETED          
def test_invalid_transition():
    actual = update_booking_status("PENDING", "COMPLETED")
    assert actual == "INVALID TRANSITION"  # Invalid transition should return "INVALID TRANSITION"    