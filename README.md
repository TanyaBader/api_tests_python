# Python API Tests — Restful Booker (`pytest` + `httpx`)

🌐 [Читать на русском](README.ru.md)

Automated REST API test suite in Python using `pytest` and `httpx` against the **Restful Booker** test API, structured with a dedicated API client, reusable fixtures with automatic test-data cleanup, positive and negative checks, and GitHub Actions CI.

## Repository Structure

| Path | Description |
| :--- | :--- |
| [`.github/workflows/api-tests.yml`](.github/workflows/api-tests.yml) | GitHub Actions workflow running `pytest -v` on `push` / `pull_request` to `main` or manual `workflow_dispatch` |
| [`clients/booking_client.py`](clients/booking_client.py) | `BookingClient` wrapper around `httpx.Client` for `/auth` and `/booking` endpoints |
| [`conftest.py`](conftest.py) | Session & test fixtures (`api_client`, `auth_token`, `booking_payload`, `created_booking` with cleanup) |
| [`tests/test_bookings.py`](tests/test_bookings.py) | Positive CRUD and negative (`404`, invalid/missing token) API tests |
| [`requirements.txt`](requirements.txt) | Pinned Python dependencies (`pytest`, `httpx`) |

## Test Scenarios Covered
- **Create & Read Booking:** Creates a booking and verifies HTTP `200` and response fields (`firstname`, `lastname`, `totalprice`, `depositpaid`, `bookingdates`).
- **Partial Update (`PATCH`):** Updates `totalprice` and `additionalneeds` with an authenticated token and checks HTTP `200` and updated fields.
- **Delete & Verify `404`:** Deletes a booking (`201 Created`) and confirms subsequent `GET` returns `404 Not Found`.
- **Negative Checks:** Verifies `404 Not Found` for a non-existent booking ID and `401`/`403` when attempting `PATCH` with an invalid token.

## How to Run Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```