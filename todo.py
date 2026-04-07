import os

# Load tasks from file if it exists
tasks = []
if os.path.exists("tasks.txt"):
    with open("tasks.txt", "r") as f:
        tasks = [line.strip() for line in f.readlines()]

while True:
    print("\n1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        if not tasks:
            print("No tasks yet!")
        else:
            for i, task in enumerate(tasks):
                print(f"{i+1}. {task}")

    elif choice == "2":
        task = input("Enter new task: ")
        tasks.append(task)
        print("✅ Task added!")

        # Save tasks to file
        with open("tasks.txt", "w") as f:
            for t in tasks:
                f.write(t + "\n")

    elif choice == "3":
        if not tasks:
            print("No tasks to delete!")
        else:
            for i, task in enumerate(tasks):
                print(f"{i+1}. {task}")
            num = input("Enter task number to delete: ")
            if num.isdigit():
                num = int(num)
                if 0 < num <= len(tasks):
                    tasks.pop(num - 1)
                    print("Task deleted!")

                    # Save tasks to file
                    with open("tasks.txt", "w") as f:
                        for t in tasks:
                            f.write(t + "\n")
                else:
                    print("Invalid number!")
            else:
                print("Please enter a valid number!")

    elif choice == "4":
        break

    else:
        print("Invalid choice!")
