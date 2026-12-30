# Python Data Structures Project

# 1. Dictionary: Student ka record
students = {
    101: {"name": "Ali", "marks": 85},
    102: {"name": "Ahmed", "marks": 90},
    103: {"name": "Sara", "marks": 78}
}

# 2. List: Students ki IDs
student_ids = [101, 102, 103]

# 3. Stack: Recently performed actions
history = []

# 4. Queue: Students waiting for registration
registration_queue = []

# Display all students
def show_students():
    print("\n--- Student Records ---")

    for student_id in student_ids:
        student = students[student_id]

        print("ID:", student_id)
        print("Name:", student["name"])
        print("Marks:", student["marks"])
        print("-------------------")


# Add a new student
def add_student(student_id, name, marks):
    students[student_id] = {
        "name": name,
        "marks": marks
    }

    student_ids.append(student_id)
    history.append(f"Added {name}")

    print(name, "added successfully!")


# Remove a student
def remove_student(student_id):
    if student_id in students:
        name = students[student_id]["name"]

        del students[student_id]
        student_ids.remove(student_id)

        history.append(f"Removed {name}")

        print(name, "removed successfully!")
    else:
        print("Student not found!")


# Queue: Add student to waiting line
def add_to_queue(name):
    registration_queue.append(name)
    print(name, "added to registration queue.")


# Queue: Register next student
def register_next():
    if registration_queue:
        name = registration_queue.pop(0)
        print(name, "has been registered!")
    else:
        print("Queue is empty!")


# Show Stack history
def show_history():
    print("\n--- Action History ---")

    for action in reversed(history):
        print(action)


# Main program
while True:

    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Show Students")
    print("2. Add Student")
    print("3. Remove Student")
    print("4. Add to Registration Queue")
    print("5. Register Next Student")
    print("6. Show Action History")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_students()

    elif choice == "2":
        student_id = int(input("Enter ID: "))
        name = input("Enter Name: ")
        marks = int(input("Enter Marks: "))

        if student_id not in students:
            add_student(student_id, name, marks)
        else:
            print("This ID already exists!")

    elif choice == "3":
        student_id = int(input("Enter ID: "))
        remove_student(student_id)

    elif choice == "4":
        name = input("Enter student name: ")
        add_to_queue(name)

    elif choice == "5":
        register_next()

    elif choice == "6":
        show_history()

    elif choice == "7":
        print("Program closed!")
        break

    else:
        print("Invalid choice!")
