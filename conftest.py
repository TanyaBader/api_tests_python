import os
import pytest
from clients.booking_client import BookingClient


@pytest.fixture(scope="session")
def api_client() -> BookingClient:
    base_url = os.getenv("BASE_URL", "https://restful-booker.herokuapp.com")
    client = BookingClient(base_url=base_url)
    yield client
    client.close()


@pytest.fixture(scope="session")
def auth_token(api_client: BookingClient) -> str:
    username = os.getenv("BOOKER_USERNAME", "admin")
    password = os.getenv("BOOKER_PASSWORD", "password123")
    return api_client.create_token(username=username, password=password)


@pytest.fixture
def booking_payload() -> dict:
    return {
        "firstname": "Tanya_QA",
        "lastname": "Automation",
        "totalprice": 180,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25",
        },
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def created_booking(api_client: BookingClient, auth_token: str, booking_payload: dict) -> dict:
    response = api_client.create_booking(booking_payload)
    assert response.status_code == 200, f"Failed to create booking: {response.status_code} {response.text}"
    body = response.json()
    booking_id = body["bookingid"]

    yield {"id": booking_id, "data": body["booking"]}

    delete_resp = api_client.delete_booking(booking_id, auth_token)
    assert delete_resp.status_code in (201, 405)
