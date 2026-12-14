
# Python Fundamentals
# Module 05: Student Report System
# Combining Functions and Data Structures


# 01. Student Data

students = [
    {"name": "Alex", "grades": [8, 7, 9]},
    {"name": "Maria", "grades": [10, 8, 9]},
    {"name": "João", "grades": [6, 7, 5]}
]


# 02. Calculate Average

def calculate_average(grades):
    return sum(grades) / len(grades)


# 03. Check Student Status

def check_status(average):
    if average >= 7:
        return "Approved"
    else:
        return "Recovery"


# 04. Display Student Report

def display_student_report(students):
    print("=== STUDENT REPORT ===\n")

    approved_count = 0
    highest_average = 0
    lowest_average = 10
    best_student = ""

    for student in students:
        grades = student["grades"]

        average = calculate_average(grades)
        status = check_status(average)

        if average >= 7:
            approved_count += 1

        if average > highest_average:
            highest_average = average
            best_student = student["name"]

        if average < lowest_average:
            lowest_average = average

        print(
            f"{student['name']} - "
            f"Average: {average:.1f} - {status}"
        )

    print("\n=== CLASS SUMMARY ===")
    print(f"Approved students: {approved_count}")
    print(f"Total students: {len(students)}")

    print("\n=== CLASS STATISTICS ===")
    print(f"Highest average: {highest_average:.1f}")
    print(f"Lowest average: {lowest_average:.1f}")
    print(f"Best student: {best_student}")


# 05. Main Program

def main():
    display_student_report(students)


# 06. Program Entry Point

if __name__ == "__main__":
    main()
