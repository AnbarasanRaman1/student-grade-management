
# Student Grade Management System

students = []


# Function to calculate grade
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Function to add a student
def add_student():

    # Validate student name
    while True:
        name = input("Enter student name: ").strip()

        if name:
            break

        print("Student name cannot be empty.")

    # Validate student mark
    while True:
        try:
            mark = int(input("Enter student mark: "))

            if 0 <= mark <= 100:
                break

            print("Mark must be between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    grade = get_grade(mark)

    student = {
        "name": name,
        "mark": mark,
        "grade": grade
    }

    students.append(student)

    print(f"\nStudent {name} added successfully!")


# Function to display student results
def show_results():

    if not students:
        print("\nNo student records available.")
        return

    # Calculate column width based on student names
    name_width = max(20, max(len(s["name"]) for s in students))

    print("\n===== STUDENT RESULTS =====")

    print(f"{'Name':<{name_width}} {'Mark':>6} {'Grade':>8}")
    print("-" * (name_width + 16))

    for student in students:
        print(
            f"{student['name']:<{name_width}} "
            f"{student['mark']:>6} "
            f"{student['grade']:>8}"
        )

    print("-" * (name_width + 16))

    # Calculate class statistics
    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print(f"Average: {average:.1f}")
    print(f"Highest: {highest}")
    print(f"Lowest: {lowest}")


# Main function with menu loop
def main():

    while True:
        print("\n===== STUDENT GRADE MANAGER =====")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            show_results()

        elif choice == "3":
            print("Thank you! Exiting the program.")
            break

        else:
            print("Invalid choice! Please enter 1, 2 or 3.")


# Program entry point
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed safely.")
