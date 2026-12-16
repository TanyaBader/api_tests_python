import pytest


@pytest.mark.smoke
def test_create_and_get_booking(api_client, created_booking):
    booking_id = created_booking["id"]
    expected = created_booking["data"]

    response = api_client.get_booking(booking_id)
    assert response.status_code == 200

    actual = response.json()
    assert actual["firstname"] == expected["firstname"]
    assert actual["lastname"] == expected["lastname"]
    assert actual["totalprice"] == expected["totalprice"]
    assert actual["depositpaid"] == expected["depositpaid"]
    assert actual["bookingdates"] == expected["bookingdates"]


@pytest.mark.smoke
@pytest.mark.parametrize(
    ("patch_payload", "expected_fields"),
    [
        (
            {"firstname": "UpdatedAlice", "totalprice": 250},
            {"firstname": "UpdatedAlice", "totalprice": 250},
        ),
        (
            {"depositpaid": False, "additionalneeds": "Late checkout"},
            {"depositpaid": False, "additionalneeds": "Late checkout"},
        ),
    ],
    ids=["update_name_and_price", "update_deposit_and_needs"],
)
def test_partial_update_booking(
    api_client, created_booking, auth_token, patch_payload, expected_fields
):
    booking_id = created_booking["id"]

    patch_response = api_client.partial_update_booking(
        booking_id=booking_id,
        payload=patch_payload,
        token=auth_token,
    )
    assert patch_response.status_code == 200

    updated_data = patch_response.json()
    for field, expected_value in expected_fields.items():
        assert updated_data[field] == expected_value

    get_response = api_client.get_booking(booking_id)
    assert get_response.status_code == 200
    for field, expected_value in expected_fields.items():
        assert get_response.json()[field] == expected_value


@pytest.mark.smoke
def test_delete_booking_and_verify_not_found(api_client, booking_payload, auth_token):
    create_response = api_client.create_booking(booking_payload)
    assert create_response.status_code == 200
    booking_id = create_response.json()["bookingid"]

    delete_response = api_client.delete_booking(booking_id=booking_id, token=auth_token)
    assert delete_response.status_code in (200, 201)

    get_response = api_client.get_booking(booking_id)
    assert get_response.status_code == 404


@pytest.mark.negative
@pytest.mark.parametrize(
    "missing_id",
    [999999999, 0],
    ids=["very_large_non_existent_id", "zero_id"],
)
def test_get_non_existent_booking_returns_404(api_client, missing_id):
    response = api_client.get_booking(missing_id)
    assert response.status_code == 404


@pytest.mark.negative
def test_partial_update_without_token_is_forbidden(api_client, created_booking):
    booking_id = created_booking["id"]

    response = api_client.partial_update_booking(
        booking_id=booking_id,
        payload={"firstname": "Hacker"},
        token=None,
    )
    assert response.status_code in (401, 403)