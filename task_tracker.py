"""A small command-line task tracker that stores tasks in a text file."""

TASKS_FILE = "tasks.txt"


def load_tasks(path=TASKS_FILE):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []


def save_tasks(tasks, path=TASKS_FILE):
    with open(path, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task + "\n")


def print_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
    for idx, task in enumerate(tasks, 1):
        print(f"{idx}. {task}")


def main():
    tasks = load_tasks()
    while True:
        print("\n1. View Tasks\n2. Add Task\n3. Delete Task\n4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            print_tasks(tasks)
        elif choice == "2":
            new_task = input("Enter task: ").strip()
            if new_task:
                tasks.append(new_task)
                save_tasks(tasks)
            else:
                print("Task cannot be empty.")
        elif choice == "3":
            print_tasks(tasks)
            if not tasks:
                continue
            try:
                del_index = int(input("Enter task number to delete: ")) - 1
            except ValueError:
                print("Please enter a number.")
                continue
            if 0 <= del_index < len(tasks):
                tasks.pop(del_index)
                save_tasks(tasks)
            else:
                print("Invalid task number.")
        elif choice == "4":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
