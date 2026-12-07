def test_customer_name(sample_customer):
    assert sample_customer["name"] == "John"


def test_driver_name(sample_driver):
    assert sample_driver["name"] == "Peter"


def test_driver_availability(sample_driver):
    assert sample_driver["available"] is True

def test_vehicle_type(sample_driver):
    assert sample_driver["vehicle"] == "Toyota Prius"

def test_vehicle_permit(sample_driver):
    assert sample_driver["vehiclepermit"] == "ABC123"

def test_special_requests(sample_driver):
    assert sample_driver["special_requests"] == "Wheelchair accessible"
