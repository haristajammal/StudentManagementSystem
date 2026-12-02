def calculate_grade(mark):
    if not isinstance(mark, (int, float)) or isinstance(mark, bool):
        raise ValueError("Invalid mark")

    if mark < 0 or mark > 100:
        raise ValueError("Mark must be between 0 and 100")

    if mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "F"