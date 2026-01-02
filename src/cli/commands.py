# src/cli/commands.py

import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="In-Memory Todo Application")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new todo task")
    add_parser.add_argument("description", type=str, help="Description of the task")

    # List command
    list_parser = subparsers.add_parser("list", help="List all todo tasks")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update an existing todo task")
    update_parser.add_argument("id", type=int, help="ID of the task to update")
    update_parser.add_argument("new_description", type=str, help="New description for the task")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a todo task as complete")
    complete_parser.add_argument("id", type=int, help="ID of the task to mark complete")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a todo task")
    delete_parser.add_argument("id", type=int, help="ID of the task to delete")

    return parser.parse_args()
