import mysql.connector as sql

try:
    conn = sql.connect(
        host='localhost',
        user='root',
        password='lubna2418'  # corrected parameter name
    )
    
    if conn.is_connected():
        cur = conn.cursor()
        cur.execute("CREATE DATABASE IF NOT EXISTS dental_management_system")
        print("Database created successfully")
        cur.close()
        conn.close()
except sql.Error as e:
    print("Error while connecting to MySQL", e)