from database.db import get_cursor
from logger import logger

def add_employee(data):
    try:
        conn, cur = get_cursor()
        cur.execute(
            """
            INSERT INTO employee_record
            (Employee_Name, Proffession, Salary_Amount, Address, Phone_Number)
            VALUES(%s,%s,%s,%s,%s)
            """,
            (
                data['name'].upper(), 
                data['prof'].upper(), 
                data['sal'], 
                data['add'].upper(), 
                data['phone']
             )
        )
        conn.commit()
        logger.info(f"Employee added: {data['name']}")
        conn.close()
        return True
    except Exception as e:
        logger.error(f"Error while adding Employee: {e}")
        return False


def get_doctors():
    try:
        conn, cur = get_cursor()

        cur.execute("""
            SELECT Employee_Name
            FROM employee_record
        """)

        doctors = cur.fetchall()
        conn.close()
        return doctors

    except Exception as e:
        logger.error(f"Error while fetching doctors: {e}")
        return []