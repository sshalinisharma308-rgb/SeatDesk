from fastapi.testclient import TestClient
from main import app


client = TestClient(app)


def test_openapi_schema_is_available():
    response = client.get("/openapi.json")

    assert response.status_code == 200


def test_required_api_endpoints_are_registered():
    response = client.get("/openapi.json")
    paths = response.json()["paths"]

    assert "/trips" in paths
    assert "/bookings/" in paths
    assert "/auth/login" in paths


def test_booking_requires_authentication():
    response = client.post(
        "/bookings/",
        json={
            "trip_id": 1,
            "seats": 1
        }
    )

    assert response.status_code == 401