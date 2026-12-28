# tests/test_health.py
def test_health_check(client):
    response = client.get("/api/health/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "1.0"}


def test_root_identifies_student(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["student_name"] == "Danny Alexander Guamán Pillajo"


def test_debug_users_sample_requires_authentication(client):
    response = client.get("/api/_debug/users-sample/")
    assert response.status_code == 401


def test_debug_users_sample_returns_demo_user_to_authenticated_client(client):
    client.post(
        "/api/auth/register/",
        json={
            "username": "debug_reader",
            "email": "debug@test.com",
            "password": "clave12345",
            "password2": "clave12345",
        },
    )
    login = client.post(
        "/api/auth/login/",
        json={"username": "debug_reader", "password": "clave12345"},
    )
    access = login.json()["access"]

    response = client.get(
        "/api/_debug/users-sample/",
        headers={"Authorization": f"Bearer {access}"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["username"] == "usuario_demo"
    assert "hashed_password" not in body