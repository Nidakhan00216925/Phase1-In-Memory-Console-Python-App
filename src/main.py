from src.services.todo_service import TodoService
from src.cli.display import display_tasks_list, display_message


def main():
    todo_service = TodoService()

    # Welcome message (shown once)
    print("=" * 30)
    print("  WELCOME TO NIDA'S TODO APP  ")
    print("=" * 30)
    
    while True:
        print("\n==== TODO APP MENU ====")
        print("1. Add task")
        print("2. List tasks")
        print("3. Edit task")
        print("4. Complete task")
        print("5. Delete task")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            desc = input("Enter task description: ").strip()
            if not desc:
                display_message("Task description cannot be empty.")
                continue

            task = todo_service.add_task(desc)
            display_message(f"Task added with ID {task.id}")

        elif choice == "2":
            tasks = todo_service.list_tasks()
            display_tasks_list(tasks)

        elif choice == "3":
            try:
                task_id = int(input("Enter task ID to edit: "))
                new_desc = input("Enter new task description: ").strip()

                if not new_desc:
                    display_message("Task description cannot be empty.")
                    continue

                updated_task = todo_service.update_task(task_id, new_desc)
                if updated_task:
                    display_message("Task updated successfully.")
                else:
                    display_message("Task not found.")
            except ValueError:
                display_message("Please enter a valid number.")

        elif choice == "4":
            try:
                task_id = int(input("Enter task ID: "))
                if todo_service.mark_complete(task_id):
                    display_message("Task marked complete ✔.")
                else:
                    display_message("Task not found.")
            except ValueError:
                display_message("Please enter a valid number.")

        elif choice == "5":
            try:
                task_id = int(input("Enter task ID: "))
                if todo_service.delete_task(task_id):
                    display_message("Task deleted.")
                else:
                    display_message("Task not found.")
            except ValueError:
                display_message("Please enter a valid number.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
