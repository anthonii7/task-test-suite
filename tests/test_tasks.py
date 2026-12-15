# every test follows Arrange / Act / Assert
# and gets a brand new empty database from the client fixture


def make_task(client, title="Buy groceries", **extra):
    """helper: create a task and return its JSON"""
    response = client.post("/tasks/", json={"title": title, **extra})
    assert response.status_code == 201, response.text
    return response.json()


def test_create_task(client):
    # Arrange
    new_task = {"title": "Finish FastAPI module", "description": "Lessons 9-12"}

    # Act
    response = client.post("/tasks/", json=new_task)

    # Assert
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Finish FastAPI module"
    assert data["description"] == "Lessons 9-12"
    assert data["completed"] is False
    assert "id" in data


def test_list_tasks(client):
    # Arrange
    make_task(client, "Task one")
    make_task(client, "Task two")

    # Act
    response = client.get("/tasks/")

    # Assert
    assert response.status_code == 200
    titles = [t["title"] for t in response.json()]
    assert isinstance(response.json(), list)
    assert titles == ["Task one", "Task two"]


def test_get_task_by_id(client):
    # Arrange
    task = make_task(client, "Walk the dog")

    # Act
    response = client.get(f"/tasks/{task['id']}")

    # Assert
    assert response.status_code == 200
    assert response.json()["id"] == task["id"]
    assert response.json()["title"] == "Walk the dog"


def test_get_nonexistent_task_returns_404(client):
    # Arrange - nothing, the database is empty

    # Act
    response = client.get("/tasks/9999")

    # Assert
    assert response.status_code == 404


def test_patch_task(client):
    # Arrange
    task = make_task(client, "Study for quiz", description="Module 5")

    # Act - only send the field we want to change
    response = client.patch(f"/tasks/{task['id']}", json={"completed": True})

    # Assert - completed changed, everything else stayed the same
    assert response.status_code == 200
    data = response.json()
    assert data["completed"] is True
    assert data["title"] == "Study for quiz"
    assert data["description"] == "Module 5"


def test_delete_task(client):
    # Arrange
    task = make_task(client, "Delete me")

    # Act
    response = client.delete(f"/tasks/{task['id']}")

    # Assert - it's deleted, and a follow-up GET can't find it
    assert response.status_code == 200
    assert client.get(f"/tasks/{task['id']}").status_code == 404


def test_create_task_invalid_data_returns_422(client):
    # Arrange
    bad_task = {"title": ""}

    # Act
    response = client.post("/tasks/", json=bad_task)

    # Assert
    assert response.status_code == 422


def test_duplicate_task_title_returns_409(client):
    # Arrange
    make_task(client, "Only one of me")

    # Act
    response = client.post("/tasks/", json={"title": "Only one of me"})

    # Assert
    assert response.status_code == 409
