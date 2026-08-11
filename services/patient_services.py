from database.db import get_cursor
from logger import logger

def add_patient(data):
    try:
        conn, cur = get_cursor()
        cur.execute(
            """
            INSERT INTO patient_record
            (Patient_Name, Age, DOCTOR_CONSULTED, Address, Phone_Number)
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
        logger.info(f"Patient added: {data['name']}")
        conn.close()
        return True
    except Exception as e:
        logger.error(f"Error while adding patient: {e}")
        return False

# def doctor_exists(doctor_name):
#     try:
#         conn, cur = get_cursor()
#         cur.execute("SELECT * FROM EMPLOYEE_RECORD WHERE Employee_Name=%s",(doctor_name.strip().upper(),))
#         doctor = cur.fetchone()
#         conn.close()
#         return doctor is not None
#     except Exception as e:
#         logger.error(f"Error while checking doctor: {e}")
#         return False

def doctor_exists(doctor_name):
    try:
        conn, cur = get_cursor()

        doctor_name = doctor_name.strip().upper()
        cur.execute(
            """
            SELECT Employee_Name
            FROM employee_record
            WHERE TRIM(UPPER(Employee_Name)) = %s
            """,
            (doctor_name.strip().upper(),)
        )

        doctor = cur.fetchone()

        conn.close()
        return doctor is not None

    except Exception as e:
        print("DOCTOR EXISTS ERROR:", e)
        logger.error(f"Error while checking doctor: {e}")
        return False

def get_patients():
    try:
        conn, cur = get_cursor()
        cur.execute("SELECT * FROM patient_record")
        rows = cur.fetchall()
        conn.close()
        return rows
    except Exception as e:
        logger.error(f"Error while fetching patients: {e}")
        return []

def delete_patient(data):
    try:
        conn, cur = get_cursor()
        cur.execute(
            "DELETE FROM patient_record WHERE Patient_Name=%s",
            (data['name'].upper(),)
        )

        conn.commit()
        deleted = cur.rowcount
        if deleted > 0:
            logger.info(f"Patient deleted: {data['name']}")
        conn.close()
        return deleted
    except Exception as e:
        logger.error(f"Error while deleting patient: {e}")
        return -1
