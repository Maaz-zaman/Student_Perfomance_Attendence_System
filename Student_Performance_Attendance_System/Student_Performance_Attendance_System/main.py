import pandas as pd
from pathlib import Path
from datetime import date, datetime

BASE = Path(__file__).parent
STUDENTS = BASE / "students.csv"
ATTENDANCE = BASE / "attendance.csv"
MARKS = BASE / "marks.csv"

# Create CSV files if they do not exist.
for file, columns in {
    STUDENTS: ["student_id", "name", "department", "semester"],
    ATTENDANCE: ["date", "student_id", "status"],
    MARKS: ["student_id", "subject", "obtained", "total"]
}.items():
    if not file.exists():
        pd.DataFrame(columns=columns).to_csv(file, index=False)


def read_csv(file):
    return pd.read_csv(file, dtype=str, keep_default_na=False)


def save_csv(data, file):
    data.to_csv(file, index=False)


def next_id(ids):
    numbers = [int(x[1:]) for x in ids
               if x.upper().startswith("S") and x[1:].isdigit()]
    return f"S{max(numbers, default=0) + 1:03d}"


def student_exists(student_id):
    students = read_csv(STUDENTS)
    return (students["student_id"].str.upper() == student_id.upper()).any()
#

def add_student():
    students = red_csv(STUDENTS)
    name = input("Student name: ").strip()
    department = input("Department: ").strip()
    semester = input("Semester: ").strip()
    if not name or not department or not semester:
        print("Please complete all fields.")
        return

    sid = next_id(students["student_id"])
    row = pd.DataFrame([[sid, name, department, semester]],
                       columns=students.columns)
    save_csv(pd.concat([students, row], ignore_index=True), STUDENTS)
    print("Student added. ID:", sid)


def show_students():
    students = read_csv(STUDENTS)
    print(students.to_string(index=False) if not students.empty
          else "No students found. Add a student first.")


def mark_attendance():
    if read_csv(STUDENTS).empty:
        print("Add a student first.")
        return
    sid = input("Student ID: ").strip().upper()
    if not student_exists(sid):
        print("Student ID not found.")
        return

    day = input(f"Date YYYY-MM-DD (Enter for {date.today()}): ").strip()
    day = day or str(date.today())
    try:
        datetime.strptime(day, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format.")
        return

    answer = input("Present or Absent? (P/A): ").strip().upper()
    if answer not in ("P", "A"):
        print("Enter P or A.")
        return
    status = "Present" if answer == "P" else "Absent"

    attendance = read_csv(ATTENDANCE)
    same = ((attendance["date"] == day) &
            (attendance["student_id"].str.upper() == sid))
    if same.any():
        attendance.loc[same, "status"] = status
        print("Existing attendance updated.")
    else:
        row = pd.DataFrame([[day, sid, status]], columns=attendance.columns)
        attendance = pd.concat([attendance, row], ignore_index=True)
        print("Attendance saved.")
    save_csv(attendance, ATTENDANCE)


def add_marks():
    if read_csv(STUDENTS).empty:
        print("Add a student first.")
        return
    sid = input("Student ID: ").strip().upper()
    if not student_exists(sid):
        print("Student ID not found.")
        return
    subject = input("Subject: ").strip()
    try:
        obtained = float(input("Obtained marks: "))
        total = float(input("Total marks: "))
        if not subject or total <= 0 or obtained < 0 or obtained > total:
            print("Check subject and marks. Obtained marks must be within total.")
            return
    except ValueError:
        print("Enter valid numbers for marks.")
        return

    marks = read_csv(MARKS)
    row = pd.DataFrame([[sid, subject, obtained, total]],
                       columns=marks.columns)
    save_csv(pd.concat([marks, row], ignore_index=True), MARKS)
    print("Marks saved.")


def attendance_report():
    students = read_csv(STUDENTS)
    data = read_csv(ATTENDANCE)
    if students.empty:
        print("No students found.")
        return
    if data.empty:
        print("No attendance records found.")
        return

    summary = data.groupby("student_id").agg(
        total_days=("status", "count"),
        present_days=("status", lambda x: (x == "Present").sum())
    ).reset_index()
    summary["absent_days"] = summary["total_days"] - summary["present_days"]
    summary["attendance_percent"] = (
        summary["present_days"] / summary["total_days"] * 100
    ).round(1)
    report = students.merge(summary, on="student_id", how="left")
    for col in ["total_days", "present_days", "absent_days"]:
        report[col] = report[col].fillna(0).astype(int)
    report["attendance_percent"] = report["attendance_percent"].fillna(0)
    print(report.to_string(index=False))


def get_grade(percent):
    if percent >= 80:
        return "A"
    elif percent >= 70:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 50:
        return "D"
    return "F"


def performance_report():
    students = read_csv(STUDENTS)
    marks = read_csv(MARKS)
    if students.empty:
        print("No students found.")
        return
    if marks.empty:
        print("No marks found.")
        return

    marks["obtained"] = pd.to_numeric(marks["obtained"], errors="coerce")
    marks["total"] = pd.to_numeric(marks["total"], errors="coerce")
    marks = marks.dropna(subset=["obtained", "total"])
    marks = marks[marks["total"] > 0]
    if marks.empty:
        print("No valid marks found.")
        return

    marks["percentage"] = marks["obtained"] / marks["total"] * 100
    summary = marks.groupby("student_id").agg(
        average_percent=("percentage", "mean"),
        subjects=("subject", "count")
    ).reset_index()
    summary["average_percent"] = summary["average_percent"].round(1)
    summary["grade"] = summary["average_percent"].apply(get_grade)
    print(students.merge(summary, on="student_id", how="left").to_string(index=False))


def main():
    while True:
        print("\nSTUDENT PERFORMANCE AND ATTENDANCE SYSTEM")
        print("1. Add student")
        print("2. Show students")
        print("3. Mark attendance")
        print("4. Add marks")
        print("5. Attendance report")
        print("6. Performance report")
        print("7. Exit")
        choice = input("Choose 1-7: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            mark_attendance()
        elif choice == "4":
            add_marks()
        elif choice == "5":
            attendance_report()
        elif choice == "6":
            performance_report()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Select 1 to 7.")


if __name__ == "__main__":
    main()
