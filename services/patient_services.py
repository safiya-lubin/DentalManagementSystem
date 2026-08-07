from database.db import get_cursor

def add_patient(data):
    conn, cur = get_cursor()
    cur.execute(
        """
        INSERT INTO patient_record
        VALUES(%s,%s,%s,%s,%s)
        """,
        (
            data['name'].upper(),
            data['age'],
            data['doc'].upper(),
            data['add'].upper(),
            data['phone']
        )
    )
    conn.commit()
    conn.close()
    return True

def doctor_exists(doctor_name):
    conn, cur = get_cursor()
    print("Doctor recieved:",doctor_name)
    cur.execute("SELECT * FROM EMPLOYEE_RECORD WHERE Employee_Name=%s",(doctor_name.strip().upper(),))
    doctor = cur.fetchone()
    print("Doctor found:", doctor)
    conn.close()
    return doctor is not None

def get_patients():
    conn, cur = get_cursor()
    cur.execute("SELECT * FROM patient_record")
    rows = cur.fetchall()
    conn.close()
    return rows

def delete_patient(data):
    conn, cur = get_cursor()
    cur.execute(
        "DELETE FROM patient_record WHERE Patient_Name=%s",
        (data['name'].upper(),)
    )

    conn.commit()
    deleted = cur.rowcount
    conn.close()
    return deleted