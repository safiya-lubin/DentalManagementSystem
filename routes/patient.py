from flask import Blueprint, request, jsonify
from services.patient_services import (
    add_patient, 
    get_patients, 
    delete_patient, 
    doctor_exists)
from utils.auth import login_required

patient_bp = Blueprint("patient", __name__)


@patient_bp.route("/add_patient", methods=["POST"])
@login_required
def add_patient_route():
    data = request.get_json()
    
    #validation
    if not data.get("name"):
        return jsonify({
            "success": False,
            "message": "Name is required"
        }), 400

    if not data.get("age"):
        return jsonify({
            "success": False,
            "message": "Age is required"
        }), 400

    if not data.get("doc"):
        return jsonify({
            "success": False,
            "message": "Doctor name is required"
        }), 400
    
    if not data.get("add"):
            return jsonify({
                "success": False,
                "message": "Address is required"
            }), 400
    
    if not data.get("phone"):
        return jsonify({
            "success": False,
            "message": "Phone number is required"
        }), 400

    # Check whether the selected doctor exists
    if not doctor_exists(data["doc"]):
        return jsonify({
            "success": False,
            "message": "Doctor does not exist."
        }), 400

    result = add_patient(data)
    if result:
        return jsonify({
            "success":True, 
            "message":"Patient added successfully."
        })
    return jsonify({
        "success": False,
        "message": "Unable to add patient"
    }), 500


@patient_bp.route('/get_patients', methods=['GET'])
@login_required
def get_patients_route():
    rows = get_patients()
    if rows:
        return jsonify(rows)
    return jsonify({
        "success":False, 
        "message":"Unable to load patient data"
    })



@patient_bp.route('/delete_patient', methods=['POST'])
@login_required
def delete_patient_route():
    data = request.get_json()
    deleted = delete_patient(data)
    if deleted == -1:
        return jsonify({
            "success":False,
            "message":"Unable to delete Patient"
        }),500
    if deleted == 0:
        return jsonify({
            "success": False, 
            "message": "Patient not found"
        }), 404
    return jsonify({
        "success": True, 
        "message": "Patient deleted successfully"
    }), 200