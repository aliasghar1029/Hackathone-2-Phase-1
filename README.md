# Hackathon II Phase 1 - Todo Console App

## Description
A spec-driven in-memory Python console Todo app with:
- Basic CRUD operations
- Priorities (high/medium/low), tags, due dates
- Recurring tasks (daily/weekly/monthly) with auto-instance creation
- Overdue warnings
- Beautiful Rich UI with colored tables and panels

Built using Claude Code + Spec-Kit Plus – zero manual coding.

## Features
- Add tasks with title, description, priority, tags, due date, recurring
- List tasks in styled Rich table with status symbols, colors, overdue indicator
- Mark complete (auto-creates next recurring instance)
- Delete tasks
- Startup overdue warning

## Setup & Run
```bash
# Clone repo
git clone https://github.com/your-username/hackathon-todo-phase1.git
cd hackathon-todo-phase1

# Create virtual env
uv venv --python 3.13
source .venv/bin/activate

# Install dependencies
uv add rich

# Run app
python src/main.py
