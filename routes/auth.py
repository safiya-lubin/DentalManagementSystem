from flask import Blueprint, request, jsonify
from services.auth_services import login_user

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    success = login_user(data)
    return jsonify({"success": success})