# 🦷 MediFlow - Clinic Management System

A web-based Dental Management System built with **Flask**, **MySQL**, and vanilla **HTML/CSS/JavaScript**. It provides secure, session-based login for staff, and full CRUD management of patient and employee (doctor) records, backed by a layered service/route architecture and a Pytest test suite.

---

## ✨ Features

- 🔐 Session-based login authentication (`/login`, `/logout`, `/check_session`)
- 👨‍⚕️ Patient record management — add, view, delete
- 🧑‍💼 Employee (doctor/staff) record management — add, list
- ✅ Server-side field validation with specific error messages per field
- 🧾 Doctor-existence check before assigning a patient to a doctor
- 📝 Centralized logging of key events (logins, record changes, errors) to `logs/app.log`
- 🧪 Layered, mock-based automated test suite (route tests + service tests)

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Backend framework | Flask (Blueprints) |
| Database | MySQL (via `mysql-connector-python`) |
| Frontend | HTML5, CSS3, vanilla JavaScript (`fetch` API) |
| Auth | Flask session cookies + `login_required` decorator |
| Config | `python-dotenv` (`.env` for DB credentials & secret key) |
| Testing | Pytest + `unittest.mock` |
| Logging | Python `logging` module → `logs/app.log` |

---

## 📂 Project Structure

```
DentalManagementSystem/
│
├── app.py                     # App entry point; registers blueprints, serves the frontend
├── logger.py                  # Logging configuration
│
├── routes/                    # HTTP layer — request handling, validation, status codes
│   ├── auth.py                 # /login, /logout, /check_session
│   ├── patient.py               # /add_patient, /get_patients, /delete_patient
│   └── employee.py              # /add_employee, /get_doctors
│
├── services/                  # Business logic + database access
│   ├── auth_services.py         # login_user()
│   ├── patient_services.py      # add_patient, get_patients, delete_patient, doctor_exists
│   └── employee_services.py     # add_employee, get_doctors
│
├── database/
│   └── db.py                   # get_cursor() — MySQL connection/cursor factory
│
├── utils/
│   └── auth.py                 # login_required decorator
│
├── templates/
│   └── dental_management_system.html   # Single-page frontend (forms + fetch calls)
│
├── static/                    # CSS/JS assets (if separated from inline template)
│
├── tests/                     # Pytest suite
│   ├── test_auth.py / test_auth_route.py
│   ├── test_patient.py / test_patient_route.py
│   └── test_employee.py / test_employee_route.py
│
├── account_service.py          # Local CLI utility for provisioning login accounts
├── requirements.txt
├── Procfile                    # web: gunicorn app:app
├── .gitignore
└── .env                        # DB credentials & secret key (NOT committed)
```

---

## ⚙️ Setup & Installation

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd DentalManagementSystem
   ```

2. **Create a virtual environment and install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure environment variables**

   Create a `.env` file in the project root:
   ```
   DB_HOST=your-mysql-host
   DB_PORT=your-mysql-port
   DB_USER=your-mysql-user
   DB_PASSWORD=your-mysql-password
   DB_NAME=your-database-name
   SECRET_KEY=your-flask-secret-key
   ```
   > `.env` is git-ignored — never commit real credentials.

4. **Set up the database schema**

   Create `accounts`, `patient_record`, and `employee_record` tables in your MySQL database matching the columns used in the service layer (`User_Name`, `password`, `Patient_Name`, `Age`, `DOCTOR_CONSULTED`, `Address`, `Phone_Number`, `Employee_Name`, `Proffession`, `Salary_Amount`).

5. **Create a login account**
   ```bash
   python account_service.py
   ```

6. **Run the app locally**
   ```bash
   python app.py
   ```
   Visit `http://localhost:5000`.

7. **Run in production**
   ```bash
   gunicorn app:app
   ```
   (as configured in the `Procfile`, for platforms like Render/Heroku)

---

## 🔌 API Endpoints

| Method | Endpoint | Auth required | Description |
|---|---|---|---|
| GET | `/` | No | Serves the frontend page |
| POST | `/login` | No | Authenticates a user, starts a session |
| GET | `/check_session` | No | Returns current login state |
| POST | `/logout` | No | Clears the session |
| POST | `/add_patient` | Yes | Adds a patient record (validates fields + doctor existence) |
| GET | `/get_patients` | Yes | Returns all patient records |
| POST | `/delete_patient` | Yes | Deletes a patient by name |
| POST | `/add_employee` | Yes | Adds an employee/doctor record |
| GET | `/get_doctors` | Yes | Returns a list of employee names for the doctor dropdown |

---

## 🧪 Running Tests

```bash
pytest -v
```

The suite mocks the database cursor at the service layer and mocks service functions at the route layer, so tests run without a live database connection.

---

## 👩‍💻 Developed By

Safiya Lubin K A