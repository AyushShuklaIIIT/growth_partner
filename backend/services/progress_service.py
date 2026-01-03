def calculate_progress(tasks):
    if not tasks:
        return 0

    completed = len([t for t in tasks if t.completed])
    return int((completed / len(tasks)) * 100)
