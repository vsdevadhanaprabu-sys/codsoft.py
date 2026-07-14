tasks = []

def add_task():
    task = input("Enter a new task: ")
    tasks.append({"task": task, "completed": False})
    print("Task added successfully!\n")

def view_tasks():
    if len(tasks) == 0:
        print("\nNo tasks available.\n")
    else:
        print("\n------ TO-DO LIST ------")
        for i, task in enumerate(tasks, start=1):
            status = "✓ Completed" if task["completed"] else "✗ Pending"
            print(f"{i}. {task['task']} [{status}]")
        print()

def mark_completed():
    view_tasks()
    if len(tasks) == 0:
        return

    try:
        task_no = int(input("Enter task number to mark as completed: "))
        if 1 <= task_no <= len(tasks):
            tasks[task_no - 1]["completed"] = True
            print("Task marked as completed!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

def delete_task():
    view_tasks()
    if len(tasks) == 0:
        return

    try:
        task_no = int(input("Enter task number to delete: "))
        if 1 <= task_no <= len(tasks):
            removed = tasks.pop(task_no - 1)
            print(f"Task '{removed['task']}' deleted successfully!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

while True:
    print("       TO-DO LIST APPLICATION")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        add_task()

    elif choice == '2':
        view_tasks()

    elif choice == '3':
        mark_completed()

    elif choice == '4':
        delete_task()

    elif choice == '5':
        print("\nThank you for using the To-Do List Application!")
        break

    else:
        print("Invalid choice! Please try again.\n")
        