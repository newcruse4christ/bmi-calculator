from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get('/api/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'


def test_bmi_calculation():
    response = client.post('/api/bmi', json={'weight_kg': 70, 'height_cm': 175})
    assert response.status_code == 200
    data = response.json()
    assert data['bmi'] == 22.86
    assert data['category'] == 'Healthy weight'


def test_invalid_input():
    response = client.post('/api/bmi', json={'weight_kg': 0, 'height_cm': 175})
    assert response.status_code == 422
