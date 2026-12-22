import uuid
from datetime import datetime

from storage import load_tasks, save_tasks

def create_task(title, date, start_time, end_time,
                category, description=""):

    tasks = load_tasks()

    # Check for scheduling conflicts
    conflicts = check_time_conflict(date, start_time, end_time)

    if conflicts:
        for conflict in conflicts:
            print(
                f"Warning: '{title}' overlaps with "
                f"'{conflict['title']}'."
            )

    task = {
        "id": str(uuid.uuid4()),
        "title": title,
        "date": date,
        "start_time": start_time,
        "end_time": end_time,
        "category": category,
        "description": description,
        "completed": False
    }

    tasks.append(task)

    save_tasks(tasks)

    return task
    
def get_all_tasks():
    """Retrieve all saved activities."""
    return load_tasks()

def update_task(task_id, updates):
    """Update an existing activity."""

    tasks = load_tasks()

    allowed_fields = {
        "title",
        "date",
        "start_time",
        "end_time",
        "category",
        "description"
    }

    if not updates or not set(updates).issubset(allowed_fields):
        print("Invalid or empty updates.")
        return False

    for task in tasks:
        if task["id"] == task_id:

            task.update(updates)

            return save_tasks(tasks)

    print("Task not found.")
    return False

def complete_task(task_id):
    """Mark an activity as completed."""

    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:

            task["completed"] = True

            return save_tasks(tasks)

    print("Task not found.")
    return False

def delete_task(task_id):
    """Delete an existing activity."""

    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:

            tasks.remove(task)

            return save_tasks(tasks)

    print("Task not found.")
    return False

def check_time_conflict(date, start_time, end_time):
    """Check whether an activity overlaps with existing activities."""

    tasks = load_tasks()

    conflicts = []

    for task in tasks:

        if task["date"] == date:

            if start_time < task["end_time"] and end_time > task["start_time"]:

                conflicts.append(task)

    return conflicts