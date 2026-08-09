from unittest.mock import patch
from app import app

@patch("routes.auth.login_user")
def test_login_success(mock_login_user):
    mock_login_user.return_value = True
    client = app.test_client()
    response = client.post(
        "/login",
        json={
            "username": "ADMIN",
            "password": "admin123"
        }
    )
    data = response.get_json()
    assert response.status_code == 200
    assert data["success"] is True


@patch("routes.auth.login_user")
def test_login_creates_session(mock_login_user):
    mock_login_user.return_value = True
    client = app.test_client()
    response = client.post(
        "/login",
        json={
            "username": "ADMIN",
            "password": "admin123"
        }
    )
    assert response.status_code == 200
    with client.session_transaction() as session:
        assert session["user"] == "ADMIN"



@patch("routes.auth.login_user")
def test_login_failure(mock_login_user):
    mock_login_user.return_value = False
    client = app.test_client()
    response = client.post(
        "/login",
        json={
            "username": "ADMIN",
            "password": "wrong"
        }
    )
    data = response.get_json()
    assert response.status_code == 200
    assert data["success"] is False


def test_check_session_logged_in():
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    response = client.get("/check_session")
    data = response.get_json()
    assert response.status_code == 200
    assert data["logged_in"] is True
    assert data["username"] == "ADMIN"


def test_check_session_not_logged_in():
    client = app.test_client()
    response = client.get("/check_session")
    data = response.get_json()
    assert response.status_code == 200
    assert data["logged_in"] is False


def test_logout():
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    response = client.post("/logout")
    data = response.get_json()
    assert response.status_code == 200
    assert data["success"] is True


def test_logout_clears_session():
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    client.post("/logout")
    with client.session_transaction() as session:
        assert "user" not in session


    