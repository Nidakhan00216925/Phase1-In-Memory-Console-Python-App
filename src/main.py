# main.py
#
# Entry point for the In-Memory Todo Application.
#
# This file will handle command-line argument parsing and dispatching
# commands to the appropriate services.

import sys
from src.cli.commands import parse_args
from src.cli.display import display_tasks_list, display_message, display_error
from src.services.todo_service import TodoService
from src.domain.task import TaskStatus, Task

def main():
    """
    Main entry point of the application.
    Parses command-line arguments and dispatches commands.
    """
    todo_service = TodoService()
    args = parse_args()

    try:
        if args.command == "add":
            try:
                if not args.description or args.description.strip() == "":
                    display_error("Task description cannot be empty.")
                    return

                task = todo_service.add_task(args.description)
                display_message(f"Task '{task.description}' added with ID {task.id}.")
            except ValueError as e:
                display_error(str(e))
        elif args.command == "list":
            tasks = todo_service.list_tasks()
            display_tasks_list(tasks)
        elif args.command == "update":
            try:
                if not args.new_description or args.new_description.strip() == "":
                    display_error("New task description cannot be empty.")
                    return

                updated_task = todo_service.update_task(args.id, args.new_description)
                if updated_task:
                    display_message(f"Task ID {updated_task.id} updated to '{updated_task.description}'.")
                else:
                    display_error(f"Task with ID {args.id} not found or new description was invalid.")
            except ValueError as e:
                display_error(str(e))
        elif args.command == "complete":
            completed_task = todo_service.mark_complete(args.id)
            if completed_task:
                display_message(f"Task ID {completed_task.id} marked as complete.")
            else:
                display_error(f"Task with ID {args.id} not found.")
        elif args.command == "delete":
            if todo_service.delete_task(args.id):
                display_message(f"Task with ID {args.id} deleted.")
            else:
                display_error(f"Task with ID {args.id} not found.")
        else:
            if args.command is None:
                # Re-parse with -h to show help, as parse_args() won't show it if no command is given
                parser = parse_args.__wrapped__()
                parser.print_help()
            else:
                display_error(f"Unknown command: {args.command}. Use 'todo -h' for help.")
    except Exception as e:
        display_error(f"An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()