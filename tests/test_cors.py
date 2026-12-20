from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_pages_preflight():
    origin = "https://lisovroman44-gif.github.io"
    for method in ("GET", "POST", "PATCH", "DELETE"):
        response = client.options("/tasks", headers={
            "Origin": origin,
            "Access-Control-Request-Method": method,
            "Access-Control-Request-Headers": "content-type",
        })
        assert response.status_code == 200
        assert response.headers["access-control-allow-origin"] == origin


def test_unknown_origin():
    response = client.get("/tasks", headers={"Origin": "https://example.org"})
    assert "access-control-allow-origin" not in response.headers
