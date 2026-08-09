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
    mock_cur.execute.assert_called_once_with(
        "INSERT INTO employee_record VALUES(%s,%s,%s,%s,%s)",
        (
            "HARRY",
            "BDS",
            600000,
            "WEILS",
            "7354895660"
        )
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