import sys
import os
import json
from datetime import datetime

TASK_FILE = 'tasks.json'
VALID_STATUSES = {"todo", "in-progress", "done"}

def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    try:
        with open(TASK_FILE, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Error: tasks.json is corrupted.")
        return []

def save_tasks(tasks):
    with open(TASK_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def generate_id(tasks):
    return max([t["id"] for t in tasks], default=0) + 1

def add_task(description):
    tasks = load_tasks()
    task = {
        "id": generate_id(tasks),
        "description": description,
        "status": "todo",
        "createdAt": datetime.now().isoformat(),
        "updatedAt": datetime.now().isoformat()
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Added task: {task['id']} - {task['description']}")

def update_task(task_id, description):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = description
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print("✏️ Task updated.")
            return
    print("❌ Task not found.")

def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print("❌ Task not found.")
    else:
        save_tasks(new_tasks)
        print("🗑️ Task deleted.")

def mark_status(task_id, status):
    if status not in VALID_STATUSES:
        print(f"❌ Invalid status. Choose from: {', '.join(VALID_STATUSES)}")
        return
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"✅ Task {task_id} marked as {status}.")
            return
    print("❌ Task not found.")

def list_tasks(filter_status=None):
    tasks = load_tasks()
    filtered = [t for t in tasks if filter_status is None or t["status"] == filter_status]
    if not filtered:
        print("📭 No tasks found.")
    for task in filtered:
        print(f"[{task['id']}] {task['description']} | {task['status']} | Created: {task['createdAt']}")

def show_help():
    print("""
📌 Task Tracker CLI - BlandineTech Edition

Usage:
  python task-tracker-cli.py add "Task description"
  python task-tracker-cli.py update <id> "New description"
  python task-tracker-cli.py delete <id>
  python task-tracker-cli.py mark <id> <status>
  python task-tracker-cli.py mark-in-progress <id>
  python task-tracker-cli.py mark-done <id>
  python task-tracker-cli.py list [status]
  python task-tracker-cli.py help

Valid statuses: todo, in-progress, done
""")

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        show_help()
    elif args[0] == "add" and len(args) > 1:
        add_task(" ".join(args[1:]))
    elif args[0] == "update" and len(args) > 2:
        update_task(int(args[1]), " ".join(args[2:]))
    elif args[0] == "delete" and len(args) > 1:
        delete_task(int(args[1]))
    elif args[0] == "mark" and len(args) > 2:
        mark_status(int(args[1]), args[2])
    elif args[0] == "mark-in-progress" and len(args) > 1:
        mark_status(int(args[1]), "in-progress")
    elif args[0] == "mark-done" and len(args) > 1:
        mark_status(int(args[1]), "done")
    elif args[0] == "list":
        filter_status = args[1] if len(args) > 1 else None
        list_tasks(filter_status)
    elif args[0] == "help":
        show_help()
    else:
        print("❌ Invalid command or arguments.")
        show_help()
