# 🧭 Task Tracker CLI
[Click here](https://roadmap.sh/projects/task-tracker?fl=0)

A simple command-line interface (CLI) application to track your tasks and manage your to-do list. Built in Python, this tool helps you stay organized by letting you add, update, delete, and mark tasks—all stored locally in a JSON file.

---

## 🚀 Features

- Add new tasks with descriptions
- Update task descriptions
- Delete tasks by ID
- Mark tasks as `todo`, `in-progress`, or `done`
- List all tasks or filter by status
- Stores tasks in a local `tasks.json` file

---

## 🛠️ Requirements

- Python 3.6+
- No external libraries required

---

## 📦 Installation

1. Clone or download this repository.
2. Navigate to the project folder:
   ```bash
   cd task-tracker-cli
How to run it :
# Navigate to your project directory
cd C:\Users\user\OneDrive\Desktop\pythondev\task-tracker-cli
# Add tasks
python task-tracker-cli.py add "Complete project proposal"
python task-tracker-cli.py add "Buy groceries"
python task-tracker-cli.py add "Call client meeting"

# List all tasks
python task-tracker-cli.py list

# List tasks by status
python task-tracker-cli.py list todo
python task-tracker-cli.py list in-progress
python task-tracker-cli.py list done

# Update a task
python task-tracker-cli.py update 1 "Complete project proposal by Friday"

# Mark task status
python task-tracker-cli.py mark 1 in-progress
python task-tracker-cli.py mark-in-progress 2
python task-tracker-cli.py mark-done 3

# Delete tasks
python task-tracker-cli.py delete 1
Created by BlandineTech