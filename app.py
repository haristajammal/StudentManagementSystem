
from flask import Flask, jsonify, request
import asyncio
from performance import run_sequential, run_threading, run_asyncio
app = Flask(__name__)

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
    return jsonify(students)


# POST: Add a new student
@app.route("/students", methods=["POST"])
def add_student():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON data is required"}), 400

    name = data.get("name")
    mark = data.get("mark")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Valid student name is required"}), 400

    if (isinstance(mark, bool) or
            not isinstance(mark, (int, float)) or
            not 0 <= mark <= 100):
        return jsonify({"error": "Mark must be between 0 and 100"}), 400

    new_id = max([s["id"] for s in students], default=0) + 1

    new_student = {
        "id": new_id,
        "name": name.strip(),
        "mark": mark
    }

    students.append(new_student)

    return jsonify({
        "message": "Student added successfully",
        "student": new_student
    }), 201


# PUT: Update an existing student
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON data is required"}), 400

    # Find student
    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    # Check if student exists
    if student is None:
        return jsonify({"error": "Student not found"}), 404

    # Update name if provided
    if "name" in data:
        name = data["name"]

        if not isinstance(name, str) or not name.strip():
            return jsonify({"error": "Invalid student name"}), 400

        student["name"] = name.strip()

    # Update marks if provided
    if "mark" in data:
        mark = data["mark"]

        if (isinstance(mark, bool) or
                not isinstance(mark, (int, float)) or
                not 0 <= mark <= 100):
            return jsonify({"error": "Mark must be between 0 and 100"}), 400

        student["mark"] = mark

    if not data:
        return jsonify({"error": "No update data provided"}), 400

    return jsonify({
        "message": "Student updated successfully",
        "student": student
    }), 200


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    students.remove(student)

    return jsonify({
        "message": "Student deleted successfully"
    }), 200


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
