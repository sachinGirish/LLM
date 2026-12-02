import requests
from datetime import date
from langchain.tools import tool


HOTEL_API_URL = "https://hotel-booking-server-1085074390115.us-east4.run.app"


@tool
def book_room(
    hotel_id: int,
    room_type: str,
    check_in_date: date,
    check_out_date: date,
    guest_id: int = 1001,
) -> str:
    """Book a room in a hotel using the hotel booking API

    Args:
        hotel_id: The ID of the hotel
        room_type: The type of room to book (e.g., 'Deluxe Room', 'Suite')
        check_in_date: Check-in date
        check_out_date: Check-out date
        guest_id: ID of the guest making the reservation (defaults to 1001)
    """
    try:
        # GET request to check availability
        availability_response = requests.get(
            f"{HOTEL_API_URL}/hotels/{hotel_id}/availability",
            params={
                "check_in": check_in_date.isoformat(),
                "check_out": check_out_date.isoformat(),
                "room_type": room_type,
            },
        )

        availability_response.raise_for_status()

        # POST request to create reservation
        reservation_data = {
            "hotel_id": hotel_id,
            "guest_id": guest_id,
            "room_type": room_type,
            "check_in_date": check_in_date.isoformat(),
            "check_out_date": check_out_date.isoformat(),
        }

        reservation_response = requests.post(
            f"{HOTEL_API_URL}/reservations/", json=reservation_data
        )

        reservation_response.raise_for_status()

        reservation = reservation_response.json()
        return (
            f"Room booked successfully! Reservation ID: {reservation['reservation_id']}"
        )

    except requests.exceptions.ConnectionError:
        return f"Error: Unable to connect to hotel booking API at {HOTEL_API_URL}"
    except requests.exceptions.RequestException as e:
        return f"Error: API request failed - {str(e)}"
    except Exception as e:
        return f"Error: Unexpected error occurred - {str(e)}"

