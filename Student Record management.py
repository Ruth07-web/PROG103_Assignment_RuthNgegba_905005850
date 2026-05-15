# Student Record Management System (Advanced Version)

students = []

# Function to assign grade
def get_grade(score):
    if score >= 70:
        return "A"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C"
    elif score >= 45:
        return "D"
    else:
        return "F"


# Add student
def add_student():
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")
    score = float(input("Enter student score: "))

    grade = get_grade(score)

    student = {
        "name": name,
        "id": student_id,
        "score": score,
        "grade": grade
    }

    students.append(student)
    print("✅ Student added successfully!\n")


# Display students
def display_students():
    if len(students) == 0:
        print("❌ No student records found.\n")
        return

    print("\n--- Student Records ---")
    for student in students:
        print(f"Name: {student['name']} | ID: {student['id']} | Score: {student['score']} | Grade: {student['grade']}")
    print()


# Search student
def search_student():
    search_id = input("Enter student ID to search: ")

    for student in students:
        if student["id"] == search_id:
            print("\n✅ Student Found:")
            print(f"Name: {student['name']}, Score: {student['score']}, Grade: {student['grade']}\n")
            return

    print("❌ Student not found.\n")


# Delete student
def delete_student():
    delete_id = input("Enter student ID to delete: ")

    for student in students:
        if student["id"] == delete_id:
            students.remove(student)
            print("✅ Student deleted successfully.\n")
            return

    print("❌ Student not found.\n")


# Average score
def calculate_average():
    if len(students) == 0:
        print("❌ No records available.\n")
        return

    total = sum(student["score"] for student in students)
    average = total / len(students)

    print(f"📊 Average Score: {average:.2f}\n")


# Main loop
while True:
    print("===== STUDENT RECORD MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Calculate Average Score")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        calculate_average()
    elif choice == "6":
        print("Exiting system...")
        break
    else:
        print(" Invalid choice. Try again.\n")