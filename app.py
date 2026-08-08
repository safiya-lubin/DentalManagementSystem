from flask import Flask, render_template, request, jsonify, session
import os
from dotenv import load_dotenv
load_dotenv()

from routes.auth import auth_bp
from routes.patient import patient_bp
from routes.employee import employee_bp

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")
app.register_blueprint(auth_bp)
app.register_blueprint(patient_bp)
app.register_blueprint(employee_bp)

@app.route('/')
def home():
    return render_template('dental_management_system.html')


if __name__ == '__main__':
    app.run()