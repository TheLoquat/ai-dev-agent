from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_todo_lifecycle() -> None:
    create_response = client.post(
        "/todos",
        json={"title": "Ship demo", "description": "Run tests and upload to GitHub"},
    )
    assert create_response.status_code == 201
    created = create_response.json()
    assert created["id"] >= 1
    assert created["title"] == "Ship demo"
    assert created["completed"] is False

    todo_id = created["id"]
    list_response = client.get("/todos")
    assert list_response.status_code == 200
    assert any(item["id"] == todo_id for item in list_response.json())

    update_response = client.patch(
        f"/todos/{todo_id}",
        json={"description": "Reviewed by the agent pipeline"},
    )
    assert update_response.status_code == 200
    assert update_response.json()["description"] == "Reviewed by the agent pipeline"

    complete_response = client.post(f"/todos/{todo_id}/complete")
    assert complete_response.status_code == 200
    assert complete_response.json()["completed"] is True

    delete_response = client.delete(f"/todos/{todo_id}")
    assert delete_response.status_code == 204

    missing_response = client.get(f"/todos/{todo_id}")
    assert missing_response.status_code == 404


def test_validation_rejects_empty_title() -> None:
    response = client.post("/todos", json={"title": ""})
    assert response.status_code == 422
