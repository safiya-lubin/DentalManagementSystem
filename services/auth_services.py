from database.db import get_cursor

def login_user(data):
    conn, cur = get_cursor()

    username = data["username"].strip().upper()
    password = data["password"].strip().upper()

    cur.execute(
        "SELECT * FROM accounts WHERE TRIM(User_Name)=%s AND TRIM(password)=%s",
        (username, password)
    )

    user = cur.fetchone()
    conn.close()

    return user is not None