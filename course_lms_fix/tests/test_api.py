from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_user_cannot_delete_course():
    response = client.delete(
        "/admin/courses/1",
        headers={"Authorization": "Bearer user-token"},
    )
    assert response.status_code == 403


def test_admin_can_delete_course():
    response = client.delete(
        "/admin/courses/1",
        headers={"Authorization": "Bearer admin-token"},
    )
    assert response.status_code == 200
    assert response.json()["deleted_by"] == "admin01"


def test_locked_token_cannot_access_protected_api():
    response = client.get(
        "/courses",
        headers={"Authorization": "Bearer locked-token"},
    )
    assert response.status_code == 403


def test_health_check_is_public():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "UP"}


def test_cors_preflight_allowed_origin():
    response = client.options(
        "/courses",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert response.status_code == 200
    assert (
        response.headers["access-control-allow-origin"]
        == "http://localhost:5173"
    )


def test_cors_rejects_unknown_origin():
    response = client.options(
        "/courses",
        headers={
            "Origin": "https://unknown-website.com",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert "access-control-allow-origin" not in response.headers


def test_response_has_system_name_header():
    response = client.get("/health")
    assert response.headers["x-system-name"] == "Learning Management System"
