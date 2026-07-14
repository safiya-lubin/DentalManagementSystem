# import sys
# import mysql.connector as sql
# conn=sql.connect(host='localhost',user='root',passwd='lubna2418')
# cur=conn.cursor()
# if conn.is_connected:
#     cur.execute("create database dental_management_system")
#     print("Database created succefully")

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

