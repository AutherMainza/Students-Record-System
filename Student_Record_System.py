# student_record_system.py

students = []  # List to store student records


def add_student():
    """Add a new student record"""
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    course = input("Enter student course: ")

    student = {
        "name": name,
        "age": age,
        "course": course
    }
    students.append(student)
    print(f"\n✅ Student {name} added successfully!\n")


def view_students():
    """View all student records"""
    if not students:
        print("\n⚠️ No student records found.\n")
        return
    print("\n📋 Student Records:")
    for i, student in enumerate(students, start=1):
        print(f"{i}. Name: {student['name']}, Age: {student['age']}, Course: {student['course']}")
    print()


def search_student():
    """Search student by name"""
    search_name = input("Enter name to search: ")
    found = False
    for student in students:
        if student['name'].lower() == search_name.lower():
            print(f"\n🔎 Found: Name: {student['name']}, Age: {student['age']}, Course: {student['course']}\n")
            found = True
            break
    if not found:
        print(f"\n❌ Student with name '{search_name}' not found.\n")


def main():
    """Menu loop"""
    while True:
        print("=== Simple Student Record System ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("\n👋 Exiting... Goodbye!\n")
            break
        else:
            print("\n⚠️ Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
