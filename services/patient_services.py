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