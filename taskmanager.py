import json

class Task:
    def __init__(self, task, status, priority):
        self.task = task
        self.status = status
        self.priority = priority

    def __str__(self):

        if self.status == "Complete":
            color = "\033[92m"  # Green
        elif self.priority == "Urgent" or self.status == "Incomplete":
            color = "\033[91m"  # Red
        else:
            color = "\033[97m"  # White
        reset = "\033[0m"
        return f"{color}{self.task} | Priority: {self.priority} | Status: {self.status}{reset}"

tasks = []
priority_level = ["Urgent", "Standard", "Low"]
status_level = ["Incomplete", "Complete"]
functions = ["Add", "View", "Edit", "Mark tasks complete", "Delete", "Exit"]
DATA_FILE = "tasks.json"

def invalid_input():
    print("Invalid input! Please try again.\n")

def empty_list():
    print("Your list is empty!\n")

def list_tasks(sorted_tasks=None):
    task_list = sorted_tasks if sorted_tasks is not None else tasks
    for i, t in enumerate(task_list, start=1):
        print(f"{i}. {t}")

def get_choice(prompt, options):
    print(f"\n{prompt}")
    for i, opt in enumerate(options, start=1):
        print(f"{i}. {opt}")
    try:
        choice = int(input("Select an option: "))
        if 1 <= choice <= len(options):
            return choice - 1
    except ValueError:
        pass
    invalid_input()
    return None

def save_tasks():
    with open(DATA_FILE, "w") as f:
        json.dump([t.__dict__ for t in tasks], f, indent=4)

def load_tasks():
    global tasks
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            tasks = [
                Task(
                    t.get("task", "Untitled"),
                    t.get("status", "Incomplete"),   # Default if missing
                    t.get("priority", "Standard")    # Default if missing
                )
                for t in data
            ]
    except FileNotFoundError:
        tasks = []

def sort_tasks():
    priority_order = {p: i for i, p in enumerate(priority_level)}
    return sorted(
        tasks,
        key=lambda t: (t.status == "Complete", priority_order.get(t.priority, len(priority_level)))
    )

def add_task():
    print("\n--- Add Task ---")
    task_name = input("Please enter task: ")
    if not task_name.strip():
        invalid_input()
        return

    priority_index = get_choice("Select priority level:", priority_level)
    if priority_index is None:
        return

    new_task = Task(task_name, "Incomplete", priority_level[priority_index])
    tasks.append(new_task)
    save_tasks()
    print(f"'{task_name}' added to your list!\n")

def view_tasks():
    print("\n--- Your Tasks (Sorted & Color-Coded) ---")
    if not tasks:
        empty_list()
        return

    sorted_list = sort_tasks()
    list_tasks(sorted_list)
    print()

def edit_tasks():
    print("\n--- Edit Task ---")
    if not tasks:
        empty_list()
        return

    sorted_list = sort_tasks()
    list_tasks(sorted_list)
    try:
        edit_choice = int(input("Enter the number of the task to edit: "))
        if 1 <= edit_choice <= len(sorted_list):
            selected_task = sorted_list[edit_choice - 1]

            new_task_name = input("Enter new task name (leave blank to keep current): ")
            if new_task_name:
                selected_task.task = new_task_name

            priority_index = get_choice("Select new priority (or skip):", priority_level)
            if priority_index is not None:
                selected_task.priority = priority_level[priority_index]

            status_index = get_choice("Select new status (or skip):", status_level)
            if status_index is not None:
                selected_task.status = status_level[status_index]

            save_tasks()
            print("Task updated!\n")
        else:
            invalid_input()
    except ValueError:
        invalid_input()

def mark_complete():
    print("\n--- Mark Task Complete ---")
    if not tasks:
        empty_list()
        return

    sorted_list = sort_tasks()
    list_tasks(sorted_list)
    try:
        choice = int(input("Enter the number of the task to mark complete: "))
        if 1 <= choice <= len(sorted_list):
            selected_task = sorted_list[choice - 1]
            selected_task.status = "Complete"
            save_tasks()
            print(f"'{selected_task.task}' marked as complete!\n")
        else:
            invalid_input()
    except ValueError:
        invalid_input()

def delete_task():
    print("\n--- Delete Task ---")
    if not tasks:
        empty_list()
        return

    sorted_list = sort_tasks()
    list_tasks(sorted_list)
    try:
        choice = int(input("Enter the number of the task to delete: "))
        if 1 <= choice <= len(sorted_list):
            removed = sorted_list[choice - 1]
            tasks.remove(removed)
            save_tasks()
            print(f"'{removed.task}' has been deleted!\n")
        else:
            invalid_input()
    except ValueError:
        invalid_input()

def exit_program():
    print("Goodbye!")
    save_tasks()
    exit()

def main():
    load_tasks()
    menu_actions = {
        1: add_task,
        2: view_tasks,
        3: edit_tasks,
        4: mark_complete,
        5: delete_task,
        6: exit_program
    }

    while True:
        print("Welcome to your task manager!\n")
        for i, t in enumerate(functions, start=1):
            print(f"{i}. {t}")

        choice = input("\nWhat would you like to do? ")
        if choice.isdigit() and int(choice) in menu_actions:
            menu_actions[int(choice)]()
        else:
            invalid_input()

if __name__ == "__main__":
    main()
