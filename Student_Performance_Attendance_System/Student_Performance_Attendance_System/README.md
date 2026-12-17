# Student Performance and Attendance Management System

A simple Python + Pandas project using functions (procedural programming).
It does not use classes or OOP.

## Features
1. Add students (automatic IDs: S001, S002, ...)
2. Show all students
3. Mark daily attendance (Present or Absent)
4. Add subject marks
5. View attendance totals and percentage
6. View average marks, percentage and grade
7. Exit

## Files
- main.py: Python program
- students.csv: student records
- attendance.csv: attendance records
- marks.csv: subject marks
- requirements.txt: Pandas dependency

CSV files are created automatically and saved beside main.py.

## Run in VS Code
1. Extract this ZIP.
2. Open the extracted folder in VS Code.
3. Open Terminal -> New Terminal.
4. Install Pandas:
   `python -m pip install -r requirements.txt`
5. Run:
   `python main.py`

On Windows, if `python` does not work, try `py main.py`.

## Quick test
1. Choose 1 and add a student. The first ID will be S001.
2. Choose 3 and mark attendance for S001. Enter P for Present or A for Absent.
3. Choose 4 and add marks for S001.
4. Choose 5 to see attendance percentage.
5. Choose 6 to see average marks and grade.
6. Choose 7 to exit.

IDs are not case-sensitive: s001 and S001 both work.
If attendance is entered again for the same student and date, that day's status is updated.

## Grade rule used in this sample
A: 80% or more | B: 70-79% | C: 60-69% | D: 50-59% | F: below 50%.
These are example grade ranges. Change them to match your teacher's requirements if needed.
