from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_employee():
    payload = {
        "name": "Manideep",
        "email": "manideep@test.com",
        "department": "Engineering"
    }

    response = client.post("/employees", json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Manideep"
    assert data["email"] == "manideep@test.com"
    assert data["department"] == "Engineering"