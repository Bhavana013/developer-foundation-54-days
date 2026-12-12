import argparse
import json
import sys
from pathlib import Path


DEFAULT_FILE = Path(__file__).with_name("todos.json")


def load_tasks(file_path):
    try:
        with file_path.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        return []

    if not isinstance(tasks, list):
        raise ValueError("The todo file must contain a list of tasks.")

    for task in tasks:
        if (
            not isinstance(task, dict)
            or type(task.get("id")) is not int
            or not isinstance(task.get("text"), str)
            or not isinstance(task.get("completed"), bool)
        ):
            raise ValueError("The todo file contains a task with an invalid format.")

    return tasks


def save_tasks(file_path, tasks):
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)
        file.write("\n")


def main():
    parser = argparse.ArgumentParser(description="A small command-line todo list.")
    parser.add_argument(
        "--file",
        type=Path,
        default=DEFAULT_FILE,
        help="Path to the JSON file used to store tasks.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add_command = commands.add_parser("add", help="Add a task.")
    add_command.add_argument("text", help="Text describing the task.")

    commands.add_parser("list", help="Show all tasks.")

    done_command = commands.add_parser("done", help="Mark a task as complete.")
    done_command.add_argument("id", type=int, help="ID of the task to complete.")

    args = parser.parse_args()

    try:
        tasks = load_tasks(args.file)

        if args.command == "add":
            task_id = max((task["id"] for task in tasks), default=0) + 1
            tasks.append({"id": task_id, "text": args.text, "completed": False})
            save_tasks(args.file, tasks)
            print(f"Added task {task_id}: {args.text}")
        elif args.command == "list":
            if not tasks:
                print("No tasks yet. Add one with: python todo.py add \"Task text\"")
            else:
                for task in tasks:
                    status = "x" if task["completed"] else " "
                    print(f'{task["id"]}. [{status}] {task["text"]}')
        elif args.command == "done":
            task = next((item for item in tasks if item["id"] == args.id), None)
            if task is None:
                print(f"No task found with ID {args.id}.", file=sys.stderr)
                return 1
            if task["completed"]:
                print(f"Task {args.id} is already complete.")
            else:
                task["completed"] = True
                save_tasks(args.file, tasks)
                print(f"Completed task {args.id}: {task['text']}")
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
