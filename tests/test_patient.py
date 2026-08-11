from unittest.mock import patch, MagicMock
from services.patient_services import (doctor_exists, add_patient, get_patients, delete_patient)


@patch("services.patient_services.get_cursor")
def test_doctor_exists(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchone.return_value = (
        "HARRY",
        "BDS",
        600000,
        "WEILS",
        "7354895660"
    )
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    result = doctor_exists("harry")
    assert result is True


@patch("services.patient_services.get_cursor")
def test_doctor_does_not_exist(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchone.return_value = None
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    result = doctor_exists("UNKNOWN")
    assert result is False


@patch("services.patient_services.get_cursor")
def test_doctor_name_is_uppercase(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchone.return_value = ("HARRY",)
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    result = doctor_exists("  harry  ")
    assert result is True
    mock_cur.execute.assert_called_once()

    query, values = mock_cur.execute.call_args.args

    assert "SELECT Employee_Name" in query
    assert "FROM employee_record" in query
    assert "TRIM(UPPER(Employee_Name))" in query

    assert values == ("HARRY",)


@patch("services.patient_services.get_cursor")
def test_doctor_exists_database_error(mock_get_cursor):
    mock_get_cursor.side_effect = Exception("Database error")
    result = doctor_exists("HARRY")
    assert result is False


@patch("services.patient_services.get_cursor")
def test_add_patient_success(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "name": "John",
        "age": 30,
        "doc": "Harry",
        "add": "Calicut",
        "phone": "9876543210"
    }
    result = add_patient(data)
    assert result is True


@patch("services.patient_services.get_cursor")
def test_add_patient_success(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "name": "John",
        "age": 30,
        "doc": "Harry",
        "add": "Calicut",
        "phone": "9876543210"
    }
    result = add_patient(data)
    assert result is True


@patch("services.patient_services.get_cursor")
def test_add_patient_commits(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "name": "John",
        "age": 30,
        "doc": "Harry",
        "add": "Calicut",
        "phone": "9876543210"
    }
    result = add_patient(data)
    assert result is True
    mock_conn.commit.assert_called_once()


@patch("services.patient_services.get_cursor")
def test_add_patient_database_error(mock_get_cursor):
    mock_get_cursor.side_effect = Exception("Database error")
    data = {
        "name": "John",
        "age": 30,
        "doc": "Harry",
        "add": "Calicut",
        "phone": "9876543210"
    }
    result = add_patient(data)
    assert result is False


@patch("services.patient_services.get_cursor")
def test_get_patients_success(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchall.return_value = [
        ("JOHN", 30, "HARRY", "CALICUT", "9876543210"),
        ("MARY", 25, "RASHID", "KOCHI", "9876543211")
    ]
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    result = get_patients()
    assert len(result) == 2
    assert result[0][0] == "JOHN"
    assert result[1][0] == "MARY"


@patch("services.patient_services.get_cursor")
def test_get_patients_empty(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchall.return_value = []
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    result = get_patients()
    assert result == []


@patch("services.patient_services.get_cursor")
def test_get_patients_query(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchall.return_value = []
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    get_patients()
    mock_cur.execute.assert_called_once_with(
        "SELECT * FROM patient_record"
    )


@patch("services.patient_services.get_cursor")
def test_get_patients_database_error(mock_get_cursor):
    mock_get_cursor.side_effect = Exception("Database error")
    result = get_patients()
    assert result == []


@patch("services.patient_services.get_cursor")
def test_delete_patient_success(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.rowcount = 1
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "name": "John"
    }
    result = delete_patient(data)
    assert result == 1


@patch("services.patient_services.get_cursor")
def test_delete_patient_not_found(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.rowcount = 0
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "name": "Unknown"
    }
    result = delete_patient(data)
    assert result == 0


@patch("services.patient_services.get_cursor")
def test_delete_patient_query(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.rowcount = 1
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "name": "john"
    }
    delete_patient(data)
    mock_cur.execute.assert_called_once_with(
        "DELETE FROM patient_record WHERE Patient_Name=%s",
        ("JOHN",)
    )


@patch("services.patient_services.get_cursor")
def test_delete_patient_commits(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.rowcount = 1
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "name": "John"
    }
    delete_patient(data)
    mock_conn.commit.assert_called_once()


@patch("services.patient_services.get_cursor")
def test_delete_patient_database_error(mock_get_cursor):
    mock_get_cursor.side_effect = Exception("Database error")
    data = {
        "name": "John"
    }
    result = delete_patient(data)
    assert result == -1