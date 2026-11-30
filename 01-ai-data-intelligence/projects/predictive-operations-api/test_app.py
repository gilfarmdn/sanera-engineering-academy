from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_predict_rejects_out_of_range_input():
    response = client.post("/predict", json={
        "load": 100, "temperature": 0, "vibration": 0, "latency": 0
    })
    assert response.status_code == 422
