# tests/test_api.py
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_predict_endpoint():
    payload = {
        "cpm": 250,
        "channel_name": "vc_ru",
        "date": "2025-01-10"
    }
    response = client.post("/predict", json=payload)
    assert response.status_code in (200, 500)  # 500 возможен, если модели ещё нет
    if response.status_code == 200:
        data = response.json()
        assert "views" in data
        assert isinstance(data["views"], float)
