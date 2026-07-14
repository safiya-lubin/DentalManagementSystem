from flask import Flask, render_template, request, jsonify
import mysql.connector as sql

app = Flask(__name__)

import os

def get_cursor():

    conn = sql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return conn, conn.cursor()

@app.route('/')
def home():
    return render_template('dental_management_system.html')

@app.route('/login', methods=['POST'])
def login():
    conn, cur = get_cursor()
    data = request.get_json()
    username = data['username'].strip().upper()   # strip() removes spaces
    password = data['password'].strip().upper()

    cur.execute("SELECT * FROM accounts WHERE TRIM(User_Name)=%s AND TRIM(password)=%s", (username, password))
    user = cur.fetchone()
    conn.close()
    if user:
        return jsonify({"success": True})
    else:
        return jsonify({"success": False})

@app.route('/add_patient', methods=['POST'])
def add_patient():
    conn, cur = get_cursor()
    data = request.get_json()
    cur.execute("INSERT INTO patient_record VALUES(%s,%s,%s,%s,%s)",
        (data['name'].upper(), data['age'], data['doc'].upper(), data['add'].upper(), data['phone']))
    conn.commit()
    conn.close()
    return jsonify({"success": True})

@app.route('/get_patients')
def get_patients():
    conn, cur = get_cursor()
    cur.execute("SELECT * FROM patient_record")
    rows = cur.fetchall()
    conn.close()
    return jsonify(rows)

@app.route('/add_employee', methods=['POST'])
def add_employee():
    conn, cur = get_cursor()
    data = request.get_json()
    cur.execute("INSERT INTO salary_record VALUES(%s,%s,%s,%s,%s)",
        (data['name'].upper(), data['prof'].upper(), data['sal'], data['add'].upper(), data['phone']))
    conn.commit()
    conn.close()
    return jsonify({"success": True})

@app.route('/delete_patient', methods=['POST'])
def delete_patient():
    conn, cur = get_cursor()
    data = request.get_json()

    cur.execute(
        "DELETE FROM patient_record WHERE Patient_Name=%s",
        (data['name'].upper(),)
    )

    conn.commit()

    if cur.rowcount == 0:
        conn.close()
        return jsonify({"success": False, "message": "Patient not found"}), 404

    conn.close()
    return jsonify({"success": True, "message": "Patient deleted successfully"})

if __name__ == '__main__':
    app.run()