from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Task Manager API is running"

def test_create_and_get_task():
    response = client.post(
        "/tasks",
        json={"title": "Проверка лабораторной", "description": "Тест"}
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Проверка лабораторной"

    tasks_response = client.get("/tasks")
    assert tasks_response.status_code == 200
    assert len(tasks_response.json()) >= 1

def test_delete_missing_task():
    response = client.delete("/tasks/999999")
    assert response.status_code == 404
