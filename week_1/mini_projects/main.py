try:
    from week_1.mini_projects.tasks import add_task, list_tasks, complete_task, delete_task
except ModuleNotFoundError:
    from tasks import add_task, list_tasks, complete_task, delete_task


def main():
    print("Welcome to the mini project!")
    
    commands_help = """
Commands:
  add <title> [priority]  Add a task (priority: low/medium/high, default: medium)
  list                    List pending tasks
  list all                List all tasks including done
  done <id>               Mark task as complete
  delete <id>             Delete a task
  help                    Show this help
  quit                    Exit
"""
    while True:
        try:
            raw = input("> ").strip()
            if not raw:
                continue

            parts = raw.split()
            command = parts[0].lower()

            if command == "quit" or command == "exit":
                print("Exiting the mini project. Goodbye!")
                break
            elif command == "help":
                print(commands_help)
            elif command == "add":
                if len(parts) < 2:
                    print("Usage: add <title> [priority]")
                    continue
                # Last word might be priority
                if len(parts) > 2 and parts[-1] in ("low", "medium", "high"):
                    title = " ".join(parts[1:-1])
                    priority = parts[-1]
                else:
                    title = " ".join(parts[1:])
                    priority = "medium"
                add_task(title, priority)
            elif command == "list":
                show_done = len(parts) > 1 and parts[1].lower() == "all"
                list_tasks(show_done)
            elif command == "done":
                if len(parts) < 2:
                    print("Usage: done <id>")
                    continue
                task_id = int(parts[1])
                complete_task(task_id)
            
            elif command == "delete":
                if len(parts) < 2:
                    print("Usage: delete <id>")
                    continue
                task_id = int(parts[1])
                delete_task(task_id)
            
            else:
                print(f"Unknown command: '{command}'. Type 'help' for commands.")
        except ValueError as ve:
            print(f"Error: {ve}")
        except KeyboardInterrupt:
            print("\nExiting the mini project. Goodbye!")
            break

if __name__ == "__main__":
    main()