from unittest.mock import patch
from app import app

@patch("routes.patient.add_patient")
@patch("routes.patient.doctor_exists")
def test_add_patient_success(mock_doctor_exists, mock_add_patient):
    mock_doctor_exists.return_value = True
    mock_add_patient.return_value = True
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "name": "John",
        "age": 30,
        "doc": "Harry",
        "add": "Calicut",
        "phone": "9876543210"
    }
    response = client.post("/add_patient", json=data)
    result = response.get_json()
    assert response.status_code == 200
    assert result["success"] is True
    assert result["message"] == "Patient added successfully."

def test_add_patient_not_logged_in():
    client = app.test_client()
    data = {
        "name": "John",
        "age": 30,
        "doc": "Harry",
        "add": "Calicut",
        "phone": "9876543210"
    }
    response = client.post("/add_patient", json=data)
    assert response.status_code in [401, 403]


@patch("routes.patient.doctor_exists")
def test_add_patient_doctor_not_found(mock_doctor_exists):
    mock_doctor_exists.return_value = False
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "name": "John",
        "age": 30,
        "doc": "Unknown",
        "add": "Calicut",
        "phone": "9876543210"
    }
    response = client.post("/add_patient", json=data)
    result = response.get_json()
    assert response.status_code == 400
    assert result["success"] is False
    assert result["message"] == "Doctor does not exist."


@patch("routes.patient.doctor_exists")
def test_add_patient_missing_name(mock_doctor_exists):
    mock_doctor_exists.return_value = True
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "age": 30,
        "doc": "Harry",
        "add": "Calicut",
        "phone": "9876543210"
    }
    response = client.post("/add_patient", json=data)
    result = response.get_json()
    assert response.status_code == 400
    assert result["success"] is False
    assert result["message"] == "Name is required"


@patch("routes.patient.doctor_exists")
def test_add_patient_missing_age(mock_doctor_exists):
    mock_doctor_exists.return_value = True
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "name": "John",
        "doc": "Harry",
        "add": "Calicut",
        "phone": "9876543210"
    }
    response = client.post("/add_patient", json=data)
    result = response.get_json()
    assert response.status_code == 400
    assert result["success"] is False
    assert result["message"] == "Age is required"


@patch("routes.patient.add_patient")
@patch("routes.patient.doctor_exists")
def test_add_patient_database_failure(
    mock_doctor_exists,
    mock_add_patient
):
    mock_doctor_exists.return_value = True
    mock_add_patient.return_value = False
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "name": "John",
        "age": 30,
        "doc": "Harry",
        "add": "Calicut",
        "phone": "9876543210"
    }
    response = client.post("/add_patient", json=data)
    result = response.get_json()
    assert response.status_code == 500
    assert result["success"] is False
    assert result["message"] == "Unable to add patient"


@patch("routes.patient.doctor_exists")
def test_add_patient_missing_doctor(mock_doctor_exists):
    mock_doctor_exists.return_value = True
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "name": "John",
        "age": 30,
        "add": "Calicut",
        "phone": "9876543210"
    }
    response = client.post("/add_patient", json=data)
    result = response.get_json()
    assert response.status_code == 400
    assert result["success"] is False
    assert result["message"] == "Doctor name is required"



@patch("routes.patient.doctor_exists")
def test_add_patient_missing_phone(mock_doctor_exists):
    mock_doctor_exists.return_value = True
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "name": "John",
        "age": 30,
        "doc": "Harry",
        "add": "Calicut"
    }
    response = client.post("/add_patient", json=data)
    result = response.get_json()
    assert response.status_code == 400
    assert result["success"] is False
    assert result["message"] == "Phone number is required"


@patch("routes.patient.get_patients")
def test_get_patients_success(mock_get_patients):
    mock_get_patients.return_value = [
        ("JOHN", 30, "HARRY", "CALICUT", "9876543210"),
        ("MARY", 25, "RASHID", "KOCHI", "9876543211")
    ]
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    response = client.get("/get_patients")
    result = response.get_json()
    assert response.status_code == 200
    assert result == [
        ["JOHN", 30, "HARRY", "CALICUT", "9876543210"],
        ["MARY", 25, "RASHID", "KOCHI", "9876543211"]
    ]


@patch("routes.patient.get_patients")
def test_get_patients_empty(mock_get_patients):
    mock_get_patients.return_value = []
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    response = client.get("/get_patients")
    result = response.get_json()
    assert response.status_code == 200
    assert result["success"] is False
    assert result["message"] == "Unable to load patient data"


def test_get_patients_not_logged_in():
    client = app.test_client()
    response = client.get("/get_patients")
    assert response.status_code in [401, 403]


@patch("routes.patient.delete_patient")
def test_delete_patient_success(mock_delete_patient):
    mock_delete_patient.return_value = 1
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "name": "John"
    }
    response = client.post("/delete_patient", json=data)
    result = response.get_json()
    assert response.status_code == 200
    assert result["success"] is True
    assert result["message"] == "Patient deleted successfully"


@patch("routes.patient.delete_patient")
def test_delete_patient_not_found(mock_delete_patient):
    mock_delete_patient.return_value = 0
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "name": "Unknown"
    }
    response = client.post("/delete_patient", json=data)
    result = response.get_json()
    assert response.status_code == 404
    assert result["success"] is False
    assert result["message"] == "Patient not found"


@patch("routes.patient.delete_patient")
def test_delete_patient_database_error(mock_delete_patient):
    mock_delete_patient.return_value = -1
    client = app.test_client()
    with client.session_transaction() as session:
        session["user"] = "ADMIN"
    data = {
        "name": "John"
    }
    response = client.post("/delete_patient", json=data)
    result = response.get_json()
    assert response.status_code == 500
    assert result["success"] is False
    assert result["message"] == "Unable to delete Patient"


def test_delete_patient_not_logged_in():
    client = app.test_client()
    data = {
        "name": "John"
    }
    response = client.post("/delete_patient", json=data)
    assert response.status_code in [401, 403]