# ============================================
# Student Grade Calculator
# Week 2 Project
# Author: Nagaraju
# ============================================

# Colors
GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"


# Grade Function
def calculate_grade(avg):

    if avg >= 90:
        return "A", "Excellent!"

    elif avg >= 80:
        return "B", "Very Good!"

    elif avg >= 70:
        return "C", "Good!"

    elif avg >= 60:
        return "D", "Needs Improvement"

    else:
        return "F", "Failed"


# Valid Marks Function
def get_marks(subject):

    while True:

        try:
            marks = float(input(f"Enter {subject} marks: "))

            if 0 <= marks <= 100:
                return marks

            else:
                print("Marks must be between 0 and 100")

        except ValueError:
            print("Invalid input! Enter numbers only.")


# Display Results
def display_results(results):

    print("\n")
    print("=" * 70)
    print("                RESULTS")
    print("=" * 70)

    print(f"{'Name':<15} {'Average':<10} {'Grade':<10} {'Comment'}")

    print("-" * 70)

    for student in results:

        grade = student["grade"]

        if grade == "A":
            color = GREEN

        elif grade == "B":
            color = BLUE

        elif grade == "C":
            color = YELLOW

        else:
            color = RED

        print(
            color +
            f"{student['name']:<15}"
            f"{student['average']:<10.2f}"
            f"{student['grade']:<10}"
            f"{student['comment']}"
            + RESET
        )


# Statistics
def statistics(results):

    averages = []

    for student in results:
        averages.append(student["average"])

    class_avg = sum(averages) / len(averages)

    highest = max(averages)
    lowest = min(averages)

    print("\n")
    print("=" * 50)
    print("          CLASS STATISTICS")
    print("=" * 50)

    print(f"Class Average : {class_avg:.2f}")
    print(f"Highest Marks : {highest:.2f}")
    print(f"Lowest Marks  : {lowest:.2f}")


# Main Program
def main():

    results = []

    print("=" * 50)
    print("      STUDENT GRADE CALCULATOR")
    print("=" * 50)

    while True:

        try:
            num_students = int(input("Enter number of students: "))

            if num_students > 0:
                break

            else:
                print("Enter positive number!")

        except ValueError:
            print("Invalid input!")

    for i in range(num_students):

        print(f"\n=== STUDENT {i+1} ===")

        name = input("Enter student name: ")

        math = get_marks("Math")
        science = get_marks("Science")
        english = get_marks("English")

        average = (math + science + english) / 3

        grade, comment = calculate_grade(average)

        results.append({
            "name": name,
            "average": average,
            "grade": grade,
            "comment": comment
        })

    display_results(results)

    statistics(results)


if __name__ == "__main__":
    main()