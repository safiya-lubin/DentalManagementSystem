from unittest.mock import patch, MagicMock
from services.auth_services import login_user

@patch("services.auth_services.get_cursor")
def test_login_wrong_credentials(mock_get_cursor):

    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchone.return_value = None
    mock_get_cursor.return_value = (mock_conn, mock_cur)

    data = {
        "username": "wrong_user",
        "password": "wrong_password"
    }

    result = login_user(data)
    assert result is False


@patch("services.auth_services.get_cursor")
def test_login_success(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()

    mock_cur.fetchone.return_value = (
        "ADMIN",
        "admin123"
    )

    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "username": "ADMIN",
        "password": "admin123"
    }

    result = login_user(data)
    assert result is True


@patch("services.auth_services.get_cursor")
def test_login_wrong_password(mock_get_cursor):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchone.return_value = None
    mock_get_cursor.return_value = (mock_conn, mock_cur)
    data = {
        "username": "ADMIN",
        "password": "wrong_password"
    }
    result = login_user(data)
    assert result is False
    mock_cur.execute.assert_called_once_with(
        "SELECT * FROM accounts WHERE TRIM(User_Name)=%s AND TRIM(password)=%s",
        ("ADMIN", "WRONG_PASSWORD")
    )

@patch("services.auth_services.get_cursor")
def test_login_database_error(mock_get_cursor):
    mock_get_cursor.side_effect = Exception("Database connection failed")
    data = {
        "username": "ADMIN",
        "password": "admin123"
    }
    result = login_user(data)
    assert result is False