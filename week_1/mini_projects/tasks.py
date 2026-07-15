import json
from datetime import datetime
from pathlib import Path

TASKS_FILE = Path(__file__).resolve().parent / "tasks.json"
TASKS_FILE.parent.mkdir(parents=True, exist_ok=True)

# load tasks from the JSON file
def load_tasks():
    # load tasks if exists, otherwise return an empty list
    if not TASKS_FILE.exists():
        return []
    
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Error loading tasks: {e}")
        return []
    
# save tasks to the JSON file
def save_tasks(tasks):
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2)
    except IOError as e:
        raise RuntimeError(f"Error saving tasks: {e}")
    
def add_task(title, priority="medium"):
    # add a new task, priority can be "low", "medium", or "high"
    valid_priorities = {"low", "medium", "high"}
    if priority not in valid_priorities:
        raise ValueError(f"Invalid priority: {priority}. Must be one of {valid_priorities}")
    
    tasks = load_tasks()
    task_id = max((t["id"] for t in tasks), default=0) + 1

    task = {
        "id": task_id,
        "title": title,
        "priority": priority,
        "done": False,
        "created_at": datetime.now().isoformat()
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added: {task}")
    return task

# get list tasks
def list_tasks(show_done=False):
    # list all tasks, optionally filtering out completed tasks
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return []
    
    filtered = tasks if show_done else [t for t in tasks if not t["done"]]

    priority_order = {"high": 0, "medium": 1, "low": 2}
    filtered.sort(key=lambda t: priority_order[t["priority"]])

    priority_icons = {"high": "🔴", "medium": "🟡", "low": "🟢"}

    print(f"\n{'ID':>3} {'St':>2} {'Pri':>6}  Title")
    print("-" *50)
    for task in filtered:
        status = "✔" if task["done"] else "✖"
        icon = priority_icons[task["priority"]]
        print(f"{task['id']:>3} {status:>2} {icon:>6}  {task['title']}")

    print(f"\n{len(filtered)} task(s) shown.\n")

# complete a task
def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print(f"Task {task_id} is already completed.")
                return
            task["done"] = True
            save_tasks(tasks)
            print(f"Task {task_id} marked as completed.")
            return
    
    raise ValueError(f"Task with ID {task_id} not found.")

# delete task
def delete_task(task_id):
    tasks = load_tasks()
    original_tasks = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]

    if len(tasks) == original_tasks:
        raise ValueError(f"Task with ID {task_id} not found.")
    
    save_tasks(tasks)
    print(f"Task {task_id} deleted.")

