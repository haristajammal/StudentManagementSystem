
class StudentManager:
    """Manage student records and student-related operations."""

    def __init__(self):
        self.students = [
            {"id": 1, "name": "Ali", "mark": 85},
            {"id": 2, "name": "Ahmed", "mark": 75},
            {"id": 3, "name": "Sara", "mark": 90}
        ]

    def get_students(self):
        """Return all student records."""
        return self.students

    def find_student(self, student_id):
        """Find a student using their ID."""
        return next(
            (student for student in self.students
             if student["id"] == student_id),
            None
        )

    def add_student(self, name, mark):
        """Validate and add a new student."""

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Valid student name is required")

        if (isinstance(mark, bool) or
                not isinstance(mark, (int, float)) or
                not 0 <= mark <= 100):
            raise ValueError("Mark must be between 0 and 100")

        new_id = max(
            [student["id"] for student in self.students],
            default=0
        ) + 1

        new_student = {
            "id": new_id,
            "name": name.strip(),
            "mark": mark
        }

        self.students.append(new_student)
        return new_student

    def update_student(self, student_id, data):
        """Update an existing student's information."""

        student = self.find_student(student_id)

        if student is None:
            raise LookupError("Student not found")

        if not data:
            raise ValueError("No update data provided")

        if "name" in data:
            name = data["name"]

            if not isinstance(name, str) or not name.strip():
                raise ValueError("Invalid student name")

            student["name"] = name.strip()

        if "mark" in data:
            mark = data["mark"]

            if (isinstance(mark, bool) or
                    not isinstance(mark, (int, float)) or
                    not 0 <= mark <= 100):
                raise ValueError("Mark must be between 0 and 100")

            student["mark"] = mark

        return student

    def delete_student(self, student_id):
        """Delete a student using their ID."""

        student = self.find_student(student_id)

        if student is None:
            raise LookupError("Student not found")

        self.students.remove(student)
