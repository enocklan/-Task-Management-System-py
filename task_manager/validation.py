
from datetime import datetime


# Validate task title
def validate_task_title(title):
    if not title.strip():
        raise ValueError("Task title cannot be empty.")

    if len(title.strip()) < 3:
        raise ValueError("Task title must contain at least 3 characters.")

    return True


# Validate task description
def validate_task_description(description):
    if not description.strip():
        raise ValueError("Task description cannot be empty.")

    if len(description.strip()) < 5:
        raise ValueError(
            "Task description must contain at least 5 characters.")

    if len(description) > 500:
        raise ValueError("Task description cannot exceed 500 characters.")

    return True


# Validate due date
def validate_due_date(due_date):
    if not due_date.strip():
        raise ValueError("Due date cannot be empty.")

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid due date. Use YYYY-MM-DD format.")

    return True
