
from datetime import datetime

# Import validation functions
from .validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Define tasks list
tasks = []


# Add a new task
def add_task(title, description, due_date):

    # Validate task details
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    # Create task dictionary
    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    # Store task in the list
    tasks.append(task)

    print("Task added successfully!")

    return task


# Mark a task as complete
def mark_task_as_complete(index, tasks=tasks):

    if index < 1 or index > len(tasks):
        raise ValueError("Invalid task number.")

    tasks[index - 1]["completed"] = True

    print("Task marked as complete!")


# View pending tasks
def view_pending_tasks(tasks=tasks):

    pending_tasks = [
        task for task in tasks
        if not task["completed"]
    ]

    if len(pending_tasks) == 0:
        print("No pending tasks.")
        return

    print("\nPending Tasks:")

    for index, task in enumerate(pending_tasks, start=1):
        print(f"\nTask {index}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Due Date: {task['due_date']}")
        print("Status: Pending")


# Calculate task progress
def calculate_progress(tasks=tasks):

    total_tasks = len(tasks)

    if total_tasks == 0:
        progress = 0

    else:
        completed_tasks = sum(
            1 for task in tasks
            if task["completed"]
        )

        progress = (completed_tasks / total_tasks) * 100

    return progress
