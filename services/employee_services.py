from database.db import get_cursor

def add_employee(data):
    conn, cur = get_cursor()
    cur.execute("INSERT INTO employee_record VALUES(%s,%s,%s,%s,%s)",
        (data['name'].upper(), data['prof'].upper(), data['sal'], data['add'].upper(), data['phone']))
    conn.commit()
    conn.close()
    return True