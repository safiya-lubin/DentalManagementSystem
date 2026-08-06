from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()
import os

print("Current directory:", os.getcwd())
print("ENV exists:", os.path.exists(".env"))

from database.db import get_cursor
from services.auth_services import login_user
from services.patient_services import add_patient

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('dental_management_system.html')

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    success = login_user(data)
    return jsonify({"success":success})

@app.route('/add_patient', methods=['POST'])
def add_patient_route():
    data = request.get_json()
    add_patient(data)
    return jsonify({"success": True})

# @app.route('/get_patients')
# def get_patients():
#     conn, cur = get_cursor()
#     cur.execute("SELECT * FROM patient_record")
#     rows = cur.fetchall()
#     conn.close()
#     return jsonify(rows)

# @app.route('/add_employee', methods=['POST'])
# def add_employee():
#     conn, cur = get_cursor()
#     data = request.get_json()
#     cur.execute("INSERT INTO salary_record VALUES(%s,%s,%s,%s,%s)",
#         (data['name'].upper(), data['prof'].upper(), data['sal'], data['add'].upper(), data['phone']))
#     conn.commit()
#     conn.close()
#     return jsonify({"success": True})

# @app.route('/delete_patient', methods=['POST'])
# def delete_patient():
#     conn, cur = get_cursor()
#     data = request.get_json()

#     cur.execute(
#         "DELETE FROM patient_record WHERE Patient_Name=%s",
#         (data['name'].upper(),)
#     )

#     conn.commit()

#     if cur.rowcount == 0:
#         conn.close()
#         return jsonify({"success": False, "message": "Patient not found"}), 404

#     conn.close()
#     return jsonify({"success": True, "message": "Patient deleted successfully"})

if __name__ == '__main__':
    app.run()