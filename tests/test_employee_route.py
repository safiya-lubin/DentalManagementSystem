from unittest.mock import patch
from app import app


@patch("routes.employee.add_employee")
def test_add_employee_success(mock_add_employee):
    mock_add_employee.return_value = True
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "name": "Harry",
        "prof": "BDS",
        "sal": 600000,
        "add": "Weils",
        "phone": "7354895660"
    }
    response = client.post("/add_employee", json=data)
    result = response.get_json()
    assert response.status_code == 200
    assert result["success"] is True


@patch("routes.employee.add_employee")
def test_add_employee_failure(mock_add_employee):
    mock_add_employee.return_value = False
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "name": "Harry",
        "prof": "BDS",
        "sal": 600000,
        "add": "Weils",
        "phone": "7354895660"
    }
    response = client.post("/add_employee", json=data)
    result = response.get_json()
    assert response.status_code == 200
    assert result["success"] is False


def test_add_employee_not_logged_in():
    client = app.test_client()
    data = {
        "name": "Harry",
        "prof": "BDS",
        "sal": 600000,
        "add": "Weils",
        "phone": "7354895660"
    }
    response = client.post("/add_employee", json=data)
    assert response.status_code in [401, 403]


@patch("routes.employee.get_doctors")
def test_get_doctors_success(mock_get_doctors):
    mock_get_doctors.return_value = [
        ("HARRY", "BDS"),
        ("RASHID", "ORTHO"),
        ("JACOB JOHN", "UROLOGY")
    ]
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    response = client.get("/get_doctors")
    result = response.get_json()
    assert response.status_code == 200
    assert result == [
        "HARRY",
        "RASHID",
        "JACOB JOHN"
    ]



@patch("routes.employee.get_doctors")
def test_get_doctors_empty(mock_get_doctors):
    mock_get_doctors.return_value = []
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    response = client.get("/get_doctors")
    result = response.get_json()
    assert response.status_code == 200
    assert result == []


def test_get_doctors_not_logged_in():
    client = app.test_client()
    response = client.get("/get_doctors")
    assert response.status_code in [401, 403]