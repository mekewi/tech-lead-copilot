from fastapi.testclient import TestClient

def test_health_check(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_project(client: TestClient):
    response = client.post(
        "/projects",
        json={
            "name": "test-project",
            "repo_url": "https://github.com/example/test-project",
            "language": "Python",
            "description": "A project created in a test",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "test-project"
    assert data["id"] is not None


def test_get_project_not_found(client: TestClient):
    response = client.get("/projects/999")
    assert response.status_code == 404


def test_list_projects_empty(client: TestClient):
    response = client.get("/projects")
    assert response.status_code == 200
    assert response.json() == []