students = {
    "Thapelo": [75, 82, 90],
    "Avelhino": [88, 79, 85],
    "Raynold": [92, 85, 87],
    "Lucky": [80, 78, 82],
    "Nkululeko": [85, 90, 88]
}

def calculate_average(marks):
    try:
        if len(marks) == 0:
            raise ValueError("No marks found for this student")
        total = 0
        for mark in marks:
            total += mark
        return total / len(marks)
    except ZeroDivisionError:
        return 0
    except TypeError:
        print("Invalid mark found — marks must be numbers")
        return 0

def assign_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "F"

def get_recent_marks(marks):
    return marks[:2]

def print_report(student, marks, average, grade, recent):
    print("==" * 30)
    print("\t\tSTUDENT GRADE REPORT")
    print("==" * 30)
    print(f"Student\t: \t {student.upper()}")
    print(f"Marks\t: \t {marks}")
    print(f"Recent\t: \t {recent}")
    print(f"Average\t: \t {average:.1f}")
    print(f"Grade\t: \t {grade}")
    print("==" * 30)
    print("See You Next Term!")
    print("==" * 30)


try:
    student = input("Enter Student Name: ").title()
    if student not in students:
        raise ValueError(f"{student} not found in records.")
    marks = students[student]
    average = calculate_average(marks)
    grade = assign_grade(average)
    recent = get_recent_marks(marks)
    print_report(student, marks, average, grade, recent)
except ValueError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    print("Thank you for using the Student Grade Tracker.")