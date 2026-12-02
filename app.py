
from flask import Flask, jsonify, request
import asyncio

from performance import run_sequential, run_threading, run_asyncio
from student_manager import StudentManager

app = Flask(__name__)

# Create student manager object
student_manager = StudentManager()

# Sample student records
students = [
    {"id": 1, "name": "Ali", "mark": 85},
    {"id": 2, "name": "Ahmed", "mark": 75},
    {"id": 3, "name": "Sara", "mark": 90}
]


# Home page
@app.route("/")
def home():
    return """
    <h1>Student Management System</h1>
    <h2>Welcome!</h2>
    <p>Manage student records using this application.</p>
    <a href="/students">View All Students (JSON)</a>
    """



# GET: View all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(student_manager.get_students())


# POST: Add a new student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON data is required"}), 400

    try:
        student = student_manager.add_student(
            data.get("name"),
            data.get("mark")
        )
        return jsonify({
            "message": "Student added successfully",
            "student": student
        }), 201

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


# PUT: Update an existing student
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON data is required"}), 400

    try:
        student = student_manager.update_student(student_id, data)

        return jsonify({
            "message": "Student updated successfully",
            "student": student
        }), 200

    except LookupError as error:
        return jsonify({"error": str(error)}), 404

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


# DELETE: Delete a student
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    try:
        student_manager.delete_student(student_id)

        return jsonify({
            "message": "Student deleted successfully"
        }), 200

    except LookupError as error:
        return jsonify({"error": str(error)}), 404


@app.route("/process", methods=["GET"])
def process_tasks():
    mode = request.args.get("mode")

    if mode == "sequential":
        elapsed_time = run_sequential()

    elif mode == "threading":
        elapsed_time = run_threading()

    elif mode == "asyncio":
        elapsed_time = asyncio.run(run_asyncio())

    else:
        return jsonify({
            "error": "Invalid mode. Use sequential, threading, or asyncio."
        }), 400

    return jsonify({
        "mode": mode,
        "execution_time": round(elapsed_time, 2),
        "message": "All four tasks completed successfully."
    }), 200


# Run application
if __name__ == "__main__":
    app.run(debug=True)
