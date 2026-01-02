import argparse
import sys
import shlex
from datetime import datetime
from src.todo.core import TodoLibrary
from src.todo.models import Status

def format_date(d):
    return d.isoformat() if d else "None"

def list_handler(library, args):
    tasks = library.list_tasks(args.status)
    if not tasks:
        print("No tasks found.")
        return

    print(f"{'ID':<4} {'Status':<8} {'Due':<12} {'Title'}")
    print("-" * 40)
    for task in tasks:
        status_str = "DONE" if task.status == Status.DONE else "TODO"
        due_str = format_date(task.due_date)
        print(f"{task.id:<4} {status_str:<8} {due_str:<12} {task.title}")
        if task.description:
            print(f"     Desc: {task.description}")

def add_handler(library, args):
    try:
        due_date = None
        if args.due:
            due_date = datetime.strptime(args.due, "%Y-%m-%d").date()

        item = library.add_task(args.title, args.desc or "", due_date)
        print(f"Task added successfully with ID: {item.id}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)

def done_handler(library, args):
    try:
        library.complete_task(args.id)
        print(f"Task {args.id} marked as done.")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)

def undone_handler(library, args):
    try:
        library.reopen_task(args.id)
        print(f"Task {args.id} marked as incomplete.")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)

def update_handler(library, args):
    try:
        due_date = None
        if args.due:
            due_date = datetime.strptime(args.due, "%Y-%m-%d").date()

        library.update_task(args.id, args.title, args.desc, due_date)
        print(f"Task {args.id} updated successfully.")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)

def delete_handler(library, args):
    success = library.remove_task(args.id)
    if success:
        print(f"Task {args.id} deleted.")
    else:
        print(f"Error: Task with ID {args.id} not found.", file=sys.stderr)

def shell_handler(library, _args):
    print("Welcome to Todo Interactive Shell. Type 'exit' or 'quit' to leave.")

    # Create the same parser for consistency
    parser = create_parser()

    while True:
        try:
            cmd_line = input("todo> ").strip()
            if not cmd_line:
                continue

            if cmd_line.lower() in ("exit", "quit"):
                break

            cmd_args = shlex.split(cmd_line)
            # argparse's parse_args will call sys.exit() on error or -h
            # We need to catch that or use a custom error handler
            try:
                args = parser.parse_args(cmd_args)
                if hasattr(args, "func"):
                    args.func(library, args)
                else:
                    parser.print_help()
            except SystemExit:
                # Argparse handled an error or help message and exited the process
                # We want to stay in the loop, but in the current design of argparse
                # it's hard to prevent SystemExit without more subclassing.
                # Since this is a simple fix, let's just warn about SystemExit.
                continue
        except EOFError:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Unexpected error: {e}", file=sys.stderr)

def create_parser():
    parser = argparse.ArgumentParser(description="Todo Console Application", prog="todo")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Title of the task")
    add_parser.add_argument("--desc", help="Description of the task")
    add_parser.add_argument("--due", help="Due date (YYYY-MM-DD)")
    add_parser.set_defaults(func=add_handler)

    # List command
    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument("--status", choices=["all", "todo", "done"], default="all", help="Filter by status")
    list_parser.set_defaults(func=list_handler)

    # Done command
    done_parser = subparsers.add_parser("done", help="Mark a task as done")
    done_parser.add_argument("id", type=int, help="Task ID")
    done_parser.set_defaults(func=done_handler)

    # Undone command
    undone_parser = subparsers.add_parser("undone", help="Mark a task as incomplete")
    undone_parser.add_argument("id", type=int, help="Task ID")
    undone_parser.set_defaults(func=undone_handler)

    # Update command
    update_parser = subparsers.add_parser("update", help="Update an existing task")
    update_parser.add_argument("id", type=int, help="Task ID")
    update_parser.add_argument("--title", help="New title for the task")
    update_parser.add_argument("--desc", help="New description for the task")
    update_parser.add_argument("--due", help="New due date (YYYY-MM-DD)")
    update_parser.set_defaults(func=update_handler)

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID")
    delete_parser.set_defaults(func=delete_handler)

    # Shell command (only in main entry point to avoid nesting)
    return parser

def main(library: TodoLibrary):
    parser = create_parser()

    # Add shell subcommand specifically for outer main
    subparsers = [action for action in parser._actions if isinstance(action, argparse._SubParsersAction)][0]
    shell_parser = subparsers.add_parser("shell", help="Start interactive shell")
    shell_parser.set_defaults(func=shell_handler)

    args = parser.parse_args()
    if args.command:
        args.func(library, args)
    else:
        parser.print_help()

