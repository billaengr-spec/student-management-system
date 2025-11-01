
# Student Management System in Python

students = []  # List to store student data

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    course = input("Enter course: ")
    students.append({"Name": name, "Roll": roll, "Course": course})
    print("\n✅ Student added successfully!\n")

def view_students():
    if not students:
        print("\n⚠ No student records found!\n")
        return
    print("\n📋 List of Students:")
    print("-" * 40)
    for s in students:
        print(f"Name: {s['Name']}, Roll: {s['Roll']}, Course: {s['Course']}")
    print("-" * 40)

def search_student():
    roll = input("Enter roll number to search: ")
    for s in students:
        if s["Roll"] == roll:
            print("\n🎯 Student Found:")
            print(f"Name: {s['Name']}, Roll: {s['Roll']}, Course: {s['Course']}")
            return
    print("\n❌ Student not found!\n")

def delete_student():
    roll = input("Enter roll number to delete: ")
    for s in students:
        if s["Roll"] == roll:
            students.remove(s)
            print("\n🗑 Student deleted successfully!\n")
            return
    print("\n❌ Student not found!\n")

def update_student():
    roll = input("Enter roll number to update: ")
    for s in students:
        if s["Roll"] == roll:
            s["Name"] = input("Enter new name: ")
            s["Course"] = input("Enter new course: ")
            print("\n✏ Student record updated successfully!\n")
            return
    print("\n❌ Student not found!\n")

# Main Program Loop
while True:
    print("\n===== 🎓 Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        update_student()
    elif choice == '5':
        delete_student()
    elif choice == '6':
        print("\n👋 Exiting the program. Goodbye!")
        break
    else:
        print("\n⚠ Invalid choice! Please try again.\n")