import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture(scope="module")
def client():
    # The context manager runs the lifespan, so these tests use the real model.
    with TestClient(app) as test_client:
        yield test_client


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize(
    ("text", "label"),
    [
        ("غذا خیلی خوشمزه و عالی بود ممنون", "HAPPY"),
        ("غذا خیلی بد مزه است", "SAD"),
    ],
)
def test_predict(client, text, label):
    response = client.post("/api/predict", json={"text": text})
    assert response.status_code == 200
    body = response.json()
    assert body["label"] == label
    assert (body["score"] > 0.5) == (label == "SAD")


@pytest.mark.parametrize("payload", [{}, {"text": ""}, {"text": "   "}, {"text": "a" * 5001}])
def test_predict_rejects_invalid_text(client, payload):
    assert client.post("/api/predict", json=payload).status_code == 422
