from constants import GRADE_A,GRADE_B,GRADE_C,GRADE_D


def calculate_grade(mark: int | float) -> str:
    """Calculate a student's grade based on their marks."""

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Invalid mark")

    if mark < 0 or mark > 100:
        raise ValueError("Mark must be between 0 and 100")

    if mark >= GRADE_A:
        return "A"
    elif mark >= GRADE_B:
        return "B"
    elif mark >= GRADE_C:
        return "C"
    elif mark >= GRADE_D:
        return "D"
    else:
        return "F"