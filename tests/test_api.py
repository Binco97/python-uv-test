from fastapi.testclient import TestClient

from python_uv_test import app


def test_chat_returns_world_for_hello() -> None:
    client = TestClient(app)

    response = client.post("/chat", json={"message": "hello"})

    assert response.status_code == 200
    assert response.json() == {"response": "world"}


def test_chat_rejects_unknown_messages() -> None:
    client = TestClient(app)

    response = client.post("/chat", json={"message": "hi"})

    assert response.status_code == 400
    assert response.json()["detail"] == "Unsupported message"
