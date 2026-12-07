
# def calculate_fare(distance_km, price_per_km=15):
#     defare = distance_km * price_per_km
#     return fare

def calculate_fare(
    distance_km,
    time_minutes,
    base_fare=50,
    price_per_km=15,
    price_per_minute=5
):
    if distance_km < 0:
        raise ValueError("Distance cannot be negative")

    if time_minutes < 0:
        raise ValueError("Travel time cannot be negative")

    distance_cost = distance_km * price_per_km
    time_cost = time_minutes * price_per_minute

    total_fare = base_fare + distance_cost + time_cost

    return total_fare

def create_booking(
    booking_id,
    customer_name,
    pickup,
    destination,
    distance_km,
    time_minutes=0
):
    booking = {
        "booking_id": booking_id,
        "customer_name": customer_name,
        "pickup": pickup,
        "destination": destination,
        "distance_km": distance_km,
        "time_minutes": time_minutes,
        "fare": calculate_fare(distance_km, time_minutes),
        "status": "PENDING"
    }

    return booking


def confirm_booking(customer_registered, driver_available, payment_pending):

    if customer_registered and driver_available and not payment_pending:
        return "CONFIRMED"

    return "REJECTED"

def update_booking_status(current_status, new_status):

    if current_status == "PENDING" and new_status == "CONFIRMED":
        return "CONFIRMED"

    if current_status == "PENDING" and new_status == "CANCELLED":
        return "CANCELLED"
        result = update_booking_status("PENDING", "CANCELLED")
        print(result)
    if current_status == "CONFIRMED" and new_status == "IN_PROGRESS":
        return "IN_PROGRESS"

    if current_status == "CONFIRMED" and new_status == "CANCELLED":
        return "CANCELLED"
    if current_status == "IN_PROGRESS" and new_status == "COMPLETED":
       return "COMPLETED"    
    return "INVALID TRANSITION"
print(update_booking_status("PENDING", "CONFIRMED"))
print(update_booking_status("IN_PROGRESS", "COMPLETED"))
print(update_booking_status("COMPLETED", "PENDING"))