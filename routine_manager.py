from datetime import datetime
from task_manager import get_all_tasks

def get_daily_routine(date):
    """Retrieve all activities for a specific date."""
    tasks = get_all_tasks()
    daily_task= []
    for task in tasks:
        if task["date"] == date:
            daily_task.append(task)
    return daily_task

def sort_daily_routine(tasks):
    """Arrange daily activities to their starting times."""
    sorted_tasks = sorted(tasks, key=lambda task: task["start_time"])
    return sorted_tasks

def get_pending_tasks(tasks):
    """Retrieve activities that have not been completed."""
    pending_tasks = []
    for task in tasks:
        if task["completed"] == False:
            pending_tasks.append(task)
    return pending_tasks

def get_completed_tasks(tasks):
    """Retrieve activities that have been completed."""

    completed_tasks = []

    for task in tasks:
        if task["completed"] == True:
            completed_tasks.append(task)
    return completed_tasks
    
def get_daily_progress(tasks):
        """Calculate daily activity completion progress."""
        total_tasks = len(tasks)
        completed_tasks = len(get_completed_tasks(tasks))
        pending_tasks = len(get_pending_tasks(tasks))
        if total_tasks == 0:
            completion_percentage = 0
        else:
            completion_percentage = (completed_tasks / total_tasks) * 100
        
        return {
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "pending_tasks": pending_tasks,
            "completion_percentage": completion_percentage
        }
def get_routine_summary(date):
    """Generate a summary of a daily routine."""
    tasks = get_daily_routine(date)
    sorted_tasks = sort_daily_routine(tasks)
    completed_tasks = get_completed_tasks(tasks)
    pending_tasks = get_pending_tasks(tasks)
    progress = get_daily_progress(tasks)

    return {
        "date": date,
        "activities": sorted_tasks,
        "completed": completed_tasks,
        "pending": pending_tasks,
        "progress": progress 
    }

def get_next_task(date):
    """Identifythe next upcoming activity."""
    current_time = datetime.now().strftime("%H:%M")
    tasks = get_daily_routine(date)
    pending_tasks = get_pending_tasks(tasks)
    upcoming_tasks = []

    for task in pending_tasks:
        if task["start_time"] > current_time:
            upcoming_tasks.append(task)

    sorted_tasks = sort_daily_routine(upcoming_tasks)
    
    if sorted_tasks:
        return sorted_tasks[0]
    return None