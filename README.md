# Student Management System

## Project Description
This project is a Student Management System developed using Python and Flask. It allows users to manage student records and test different execution methods.

## Features
- View all students
- Add a new student
- Update student information
- Delete student records
- Calculate student grades
- Performance testing using Sequential, Threading, and Asyncio
- Automated unit testing using GitHub Actions

## Technologies Used
- Python
- Flask
- Postman
- Git and GitHub
- Python unittest
- GitHub Actions

## Project Structure
```text
StudentManagementSystem/
├── app.py
├── student_manager.py
├── grade.py
├── constants.py
├── performance.py
├── test_grade.py
├── .github/
│   └── workflows/
│       └── tests.yml
└── README.md
```

## How to Run the Project

1. Install dependencies:
   `pip install flask`

2. Run the application:
   `python app.py`

3. Open in your browser:
   `http://127.0.0.1:5000/`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /students | View students |
| POST | /students | Add student |
| PUT | /students/id | Update student |
| DELETE | /students/id | Delete student |
| GET | /process?mode=sequential | Sequential processing |
| GET | /process?mode=threading | Threading processing |
| GET | /process?mode=asyncio | Asyncio processing |

## Performance Results

| Method | Average Time |
|---|---:|
| Sequential | 8 seconds |
| Threading | 2 seconds |
| Asyncio | 2.01 seconds |

## Testing
Unit tests are written using Python unittest. GitHub Actions automatically runs the tests when code is pushed to GitHub.

## GitHub Repository
https://github.com/haristajammal/StudentManagementSystem
