
tasks = []

while True:

    print("\n===== TO-DO APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    # Add Task
    if choice == "1":

        task = input("Enter your task: ")

        tasks.append({
            "name": task,
            "completed": False
        })

        print("Task added successfully!")

    # View Tasks
    elif choice == "2":

        if len(tasks) == 0:
            print("No tasks available!")

        else:
            for index, task in enumerate(tasks, start=1):

                if task["completed"]:
                    status = "Completed"
                else:
                    status = "Pending"

                print(index, task["name"], "-", status)

    # Complete Task
    elif choice == "3":

        for index, task in enumerate(tasks, start=1):
            print(index, task["name"])

        number = int(input("Enter task number to complete: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task completed!")

        else:
            print("Invalid task number!")

    # Delete Task
    elif choice == "4":

        for index, task in enumerate(tasks, start=1):
            print(index, task["name"])

        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):
            deleted = tasks.pop(number - 1)
            print("Deleted:", deleted["name"])

        else:
            print("Invalid task number!")

    # Exit
    elif choice == "5":

        print("To-Do Application Closed!")
        break

    else:
        print("Invalid choice! Try again.")
