from clients.booking_client import BookingClient


def test_create_and_get_booking(api_client: BookingClient, created_booking: dict, booking_payload: dict) -> None:
    booking_id = created_booking["id"]
    response = api_client.get_booking(booking_id)

    assert response.status_code == 200
    body = response.json()
    assert body["firstname"] == booking_payload["firstname"]
    assert body["lastname"] == booking_payload["lastname"]
    assert body["totalprice"] == booking_payload["totalprice"]
    assert body["depositpaid"] is True
    assert body["bookingdates"]["checkin"] == booking_payload["bookingdates"]["checkin"]
    assert body["bookingdates"]["checkout"] == booking_payload["bookingdates"]["checkout"]


def test_partial_update_booking(api_client: BookingClient, created_booking: dict, auth_token: str) -> None:
    booking_id = created_booking["id"]
    patch_payload = {
        "totalprice": 240,
        "additionalneeds": "Late checkout",
    }

    response = api_client.partial_update_booking(booking_id, patch_payload, auth_token)
    assert response.status_code == 200

    updated = response.json()
    assert updated["totalprice"] == 240
    assert updated["additionalneeds"] == "Late checkout"
    assert updated["firstname"] == created_booking["data"]["firstname"]


def test_delete_booking_and_verify_not_found(
    api_client: BookingClient,
    booking_payload: dict,
    auth_token: str,
) -> None:
    create_resp = api_client.create_booking(booking_payload)
    assert create_resp.status_code == 200
    booking_id = create_resp.json()["bookingid"]

    delete_resp = api_client.delete_booking(booking_id, auth_token)
    assert delete_resp.status_code == 201

    get_after_delete = api_client.get_booking(booking_id)
    assert get_after_delete.status_code == 404


def test_get_non_existent_booking_returns_404(api_client: BookingClient) -> None:
    response = api_client.get_booking(999999999)
    assert response.status_code == 404


def test_partial_update_without_token_is_forbidden(
    api_client: BookingClient,
    created_booking: dict,
) -> None:
    booking_id = created_booking["id"]
    response = api_client.partial_update_booking(
        booking_id,
        payload={"totalprice": 500},
        token="invalid_or_missing_token",
    )
    assert response.status_code in (401, 403)
