
import mysql.connector as sql
import os 

def get_cursor():
    print("Host:", os.getenv("DB_HOST"))
    print("User:", os.getenv("DB_USER"))
    print("Database:", os.getenv("DB_NAME"))
    conn = sql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return conn, conn.cursor()

