from flask import request, Blueprint, jsonify
from services.employee_services import (add_employee, get_doctors)
from utils.auth import login_required

employee_bp = Blueprint("employee",__name__)

@employee_bp.route('/add_employee', methods=['POST'])
@login_required
def add_employee_route():
    data = request.get_json()
    success = add_employee(data)
    return jsonify({"success": success})

@employee_bp.route("/get_doctors")
@login_required
def get_doctors_route():
    doctors = get_doctors()
    doctor_list = []
    for doctor in doctors:
        doctor_list.append(doctor[0])
    return jsonify(doctor_list)