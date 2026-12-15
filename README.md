# Task API Test Suite

Module 5 exercise: a pytest test suite for a Task CRUD API, using an in-memory test database so the real one is never touched.

```
task-test-suite/
├── app/
│   ├── database.py      ← reads DATABASE_URL (tests point it at memory)
│   └── main.py          ← the Task CRUD API being tested
├── tests/
│   ├── conftest.py      ← test engine (StaticPool), TestingSessionLocal, client fixture
│   └── test_tasks.py    ← the 8 tests
├── pytest.ini
└── requirements.txt
```

The `app/` folder here is a stand-in that matches the course's provided Task API (`/tasks/`, unique titles, 409 on duplicates). The work for this exercise is the `tests/` folder.

## Run the tests

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m pytest tests/ -v
```

## The tests

| Test | Checks |
|---|---|
| `test_create_task` | POST returns 201 with the new task |
| `test_list_tasks` | GET returns 200 and a list |
| `test_get_task_by_id` | GET by id returns the right task |
| `test_get_nonexistent_task_returns_404` | Unknown id returns 404 |
| `test_patch_task` | PATCH changes only the field sent |
| `test_delete_task` | DELETE works, then a GET returns 404 |
| `test_create_task_invalid_data_returns_422` | Empty title returns 422 |
| `test_duplicate_task_title_returns_409` | Same title twice returns 409 |

Each test uses Arrange / Act / Assert and gets a fresh empty database from the `client` fixture.
