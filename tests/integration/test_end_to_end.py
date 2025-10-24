from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_end_to_end():
    # Test the root endpoint
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the API!"}

    # Test a sample API endpoint (replace with actual endpoint)
    response = client.get("/api/sample")
    assert response.status_code == 200
    assert "data" in response.json()

    # Test creating a resource (replace with actual endpoint and payload)
    response = client.post("/api/sample", json={"name": "Test"})
    assert response.status_code == 201
    assert response.json()["name"] == "Test"

    # Test fetching the created resource
    response = client.get("/api/sample/1")  # Assuming the ID is 1
    assert response.status_code == 200
    assert response.json()["name"] == "Test"