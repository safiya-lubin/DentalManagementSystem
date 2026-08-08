from database.db import get_cursor
from logger import logger

def login_user(data):
    try:
        conn, cur = get_cursor()

        username = data["username"].strip().upper()
        password = data["password"].strip().upper()

        cur.execute(
            "SELECT * FROM accounts WHERE TRIM(User_Name)=%s AND TRIM(password)=%s",
            (username, password)
        )

        user = cur.fetchone()
        conn.close()
        if user:
            logger.info(f"Login successful: {username}")
            return True
        else:
            logger.warning(f"Login failed: {username}")
            return False
    except Exception as e:
        logger.error(f"Error during login:{e}")
        return False
