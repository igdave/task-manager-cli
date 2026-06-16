from datetime import datetime, timedelta

tasks = []
next_id = 0

def add_task(title, due_date=None):
    global next_id
    if not title or not title.strip():
        raise ValueError("Title cannot be empty")
    task = {
        "id": next_id,
        "title": title,
        "due_date": due_date,
        "created_at": datetime.now().isoformat(),
        "completed": False
    }
    tasks.append(task)
    next_id += 1
    return task

def list_tasks(page_number, page_size):
    start = (page_number - 1) * page_size
    stop = start + page_size
    return tasks[start:stop]

def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return True
    return False

def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return True
    return False

def archive_old_tasks(days=30):
    removed_count = 0
    cutoff = datetime.now() - timedelta(days=days)
    tasks_to_remove = [t for t in tasks if t["created_at"] < cutoff.isoformat()]
    for task in tasks_to_remove:
        tasks.remove(task)
        removed_count += 1
    return removed_count