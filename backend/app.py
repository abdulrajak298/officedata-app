from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import pymysql

pymysql.install_as_MySQLdb()

app = Flask(__name__)
CORS(app)

# AWS RDS Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://admin:abdul2003@officedatadb.c5ogaa84a7d3.ap-south-1.rds.amazonaws.com/officedatadb"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# Employee Table
class Employee(db.Model):
    __tablename__ = "employee"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)


# Home API
@app.route("/")
def home():
    return "Backend Running Successfully"


# Get All Employees
@app.route("/employees", methods=["GET"])
def get_employees():
    employees = Employee.query.all()

    output = []
    for emp in employees:
        output.append({
            "id": emp.id,
            "name": emp.name,
            "department": emp.department,
            "email": emp.email
        })

    return jsonify(output)


# Add Employee
@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json()

    emp = Employee(
        name=data["name"],
        department=data["department"],
        email=data["email"]
    )

    db.session.add(emp)
    db.session.commit()

    return jsonify({"message": "Employee Added Successfully"})


# Update Employee
@app.route("/employees/<int:id>", methods=["PUT"])
def update_employee(id):
    emp = Employee.query.get(id)

    if emp is None:
        return jsonify({"message": "Employee Not Found"}), 404

    data = request.get_json()

    emp.name = data["name"]
    emp.department = data["department"]
    emp.email = data["email"]

    db.session.commit()

    return jsonify({"message": "Employee Updated Successfully"})


# Delete Employee
@app.route("/employees/<int:id>", methods=["DELETE"])
def delete_employee(id):
    emp = Employee.query.get(id)

    if emp is None:
        return jsonify({"message": "Employee Not Found"}), 404

    db.session.delete(emp)
    db.session.commit()

    return jsonify({"message": "Employee Deleted Successfully"})


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(host="0.0.0.0", port=5000, debug=True)
