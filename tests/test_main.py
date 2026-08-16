import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_and_get_task():
    """Create a task via POST and then retrieve it via GET to ensure the endpoints work correctly."""
    # Create a new task
    response = client.post(
        "/tasks",
        json={"title": "Test task", "description": "Test description", "completed": False},
    )
    assert response.status_code in (200, 201), f"Unexpected status code: {response.status_code}"
    data = response.json()
    assert "id" in data, "Response JSON should contain 'id'"
    task_id = data["id"]

    # Retrieve the created task
    get_resp = client.get(f"/tasks/{task_id}")
    assert get_resp.status_code == 200, f"GET task failed with status {get_resp.status_code}"
    task = get_resp.json()
    assert task["title"] == "Test task"
    assert task["description"] == "Test description"
    assert task["completed"] is False
