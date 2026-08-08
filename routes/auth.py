from flask import Blueprint, request, jsonify, session
from services.auth_services import login_user

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    success = login_user(data)
    if success:
        session["user"] = data["username"]
        print("SESSION CREATED:", session["user"])
    return jsonify({"success": success})

@auth_bp.route('/check_session')
def check_session():

    if "user" in session:
        return jsonify({
            "logged_in": True,
            "username": session["user"]
        })

    return jsonify({
        "logged_in": False
    })

@auth_bp.route('/logout', methods=['POST'])
def logout():

    session.clear()

    return jsonify({
        "success": True
    })