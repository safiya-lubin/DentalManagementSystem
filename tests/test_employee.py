from unittest.mock import patch, MagicMock
from services.employee_services import add_employee


@patch("services.employee_services.get_cursor")
def test_add_employee_success(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "name": "Harry",
        "prof": "BDS",
        "sal": 600000,
        "add": "Weils",
        "phone": "7354895660"
    }
    result = add_employee(data)
    assert result is True


@patch("services.employee_services.get_cursor")
def test_add_employee_sends_correct_data(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "name": "Harry",
        "prof": "BDS",
        "sal": 600000,
        "add": "Weils",
        "phone": "7354895660"
    }
    result = add_employee(data)
    assert result is True
    mock_cur.execute.assert_called_once()

    query, values = mock_cur.execute.call_args.args

    assert "INSERT INTO employee_record" in query
    assert "Employee_Name" in query
    assert "Proffession" in query
    assert "Salary_Amount" in query
    assert "Address" in query
    assert "Phone_Number" in query

    assert values == (
        "HARRY",
        "BDS",
        600000,
        "WEILS",
        "7354895660"
    )


@patch("services.employee_services.get_cursor")
def test_add_employee_commits(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "name": "Harry",
        "prof": "BDS",
        "sal": 600000,
        "add": "Weils",
        "phone": "7354895660"
    }
    add_employee(data)
    mock_conn.commit.assert_called_once()


@patch("services.employee_services.get_cursor")
def test_add_employee_database_error(mock_get_cursor):
    mock_get_cursor.side_effect = Exception("Database error")
    data = {
        "name": "Harry",
        "prof": "BDS",
        "sal": 600000,
        "add": "Weils",
        "phone": "7354895660"
    }
    result = add_employee(data)
    assert result is False