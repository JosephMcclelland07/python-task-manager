"""A small command-line task manager that stores tasks in JSON."""

import json
from pathlib import Path

DATA_FILE = Path("tasks.json")


def load_tasks():
    """Return saved tasks, or an empty list when none exist yet."""
    if not DATA_FILE.exists():
        return []

    try:
        return json.loads(DATA_FILE.read_text())
    except json.JSONDecodeError:
        print("Your tasks file could not be read. Starting with no tasks.")
        return []


def save_tasks(tasks):
    """Save tasks in a readable JSON file."""
    DATA_FILE.write_text(json.dumps(tasks, indent=2))


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet. Add one to get started!\n")
        return

    print("\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        status = "x" if task["done"] else " "
        priority = task.get("priority", "medium")
    print(f"{number}. [{status}] ({priority}) {task['title']}")
    print()


def add_task(tasks):
    title = input("What do you need to do? ").strip()
    if not title:
        print("A task needs a title.\n")
        return

    priority = input("Priority — low, medium, or high: ").strip().lower()

    if priority not in ["low", "medium", "high"]:
        priority = "medium"
    print("Using medium priority.")

    tasks.append({"title": title, "priority": priority, "done": False})
    save_tasks(tasks)
    print("Task added.\n")


def complete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return

    try:
        number = int(input("Which task number is complete? "))
        task = tasks[number - 1]
    except (ValueError, IndexError):
        print("Please enter a task number from the list.\n")
        return

    task["done"] = True
    save_tasks(tasks)
    print(f"Completed: {task['title']}\n")

def delete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return

    try:
        number = int(input("Which task number do you want to delete? "))
        deleted_task = tasks.pop(number - 1)
    except (ValueError, IndexError):
        print("Please enter a task number from the list.\n")
        return

    save_tasks(tasks)
    print(f"Deleted: {deleted_task['title']}\n")

def main():
    tasks = load_tasks()

    while True:
        print("1. View tasks\n2. Add a task\n3. Complete a task\n4. Delete a task\n5. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("See you next time!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.\n")


if __name__ == "__main__":
    main()
