"""A command-line to-do list saved in tasks.json."""
import json
import sys
from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if not TASKS_FILE.exists():
        return []
    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
        if not isinstance(tasks, list):
            print("Error: tasks.json must contain a JSON list. Starting empty.")
            return []
        return tasks
    except (json.JSONDecodeError, OSError) as error:
        print(f"Error reading tasks.json: {error}. Starting empty.")
        return []


def save_tasks(tasks):
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


def add_task(tasks, title):
    title = title.strip()
    if not title:
        print("Error: task title cannot be blank.")
        return
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f'Added task: "{title}"')


def list_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    print("Your tasks:")
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task.get("done", False) else " "
        print(f'[{mark}] {number}. {task["title"]}')


def complete_task(tasks, number_text):
    try:
        number = int(number_text)
    except (TypeError, ValueError):
        print("Error: task number must be a number.")
        return
    if number < 1 or number > len(tasks):
        print(f"Error: task number must be between 1 and {len(tasks)}.")
        return
    task = tasks[number - 1]
    if task.get("done", False):
        print(f'Task {number} is already completed: {task["title"]}')
        return
    task["done"] = True
    save_tasks(tasks)
    print(f'Completed task {number}: {task["title"]}')


def main(args=None):
    if args is None:
        args = sys.argv[1:]
    tasks = load_tasks()
    if not args:
        print('Usage: python todo.py add "title" | list | done NUMBER')
        return
    command = args[0].lower()
    if command == "add":
        add_task(tasks, " ".join(args[1:]))
    elif command == "list":
        list_tasks(tasks)
    elif command == "done":
        if len(args) != 2:
            print("Error: provide one task number. Example: python todo.py done 1")
        else:
            complete_task(tasks, args[1])
    else:
        print(f"Unknown command: {args[0]}")
        print('Usage: python todo.py add "title" | list | done NUMBER')


if __name__ == "__main__":
    main()
