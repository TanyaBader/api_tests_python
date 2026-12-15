import httpx


class BookingClient:
    def __init__(
        self,
        base_url: str = "https://restful-booker.herokuapp.com",
        timeout: float = 15.0,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self._client = httpx.Client(base_url=self.base_url, timeout=timeout)

    def create_token(self, username: str = "admin", password: str = "password123") -> str:
        response = self._client.post(
            "/auth",
            json={"username": username, "password": password},
            headers={"Content-Type": "application/json", "Accept": "application/json"},
        )
        response.raise_for_status()
        data = response.json()
        assert "token" in data and data["token"], f"Expected non-empty token, got: {data}"
        return data["token"]

    def create_booking(self, payload: dict) -> httpx.Response:
        return self._client.post(
            "/booking",
            json=payload,
            headers={"Content-Type": "application/json", "Accept": "application/json"},
        )

    def get_booking(self, booking_id: int) -> httpx.Response:
        return self._client.get(
            f"/booking/{booking_id}",
            headers={"Accept": "application/json"},
        )

    def partial_update_booking(self, booking_id: int, payload: dict, token: str) -> httpx.Response:
        return self._client.patch(
            f"/booking/{booking_id}",
            json=payload,
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Cookie": f"token={token}",
            },
        )

    def delete_booking(self, booking_id: int, token: str) -> httpx.Response:
        return self._client.delete(
            f"/booking/{booking_id}",
            headers={
                "Accept": "application/json",
                "Cookie": f"token={token}",
            },
        )

    def close(self) -> None:
        self._client.close()
