from datetime import datetime, timezone
from database.models import Task

def create_task(db, title, priority="Medium", deadline_str=None):
    # --- DEBUGGING PRINTS ---
    print("DEBUG: Received request to create task.")
    print(f"DEBUG: Title: {title}")
    print(f"DEBUG: Priority: {priority}")
    print(f"DEBUG: Deadline String Received: '{deadline_str}'")
    # ------------------------

    deadline_date = None
    
    # Check if a deadline string exists and is not empty
    if deadline_str and deadline_str.strip():
        try:
            deadline_date = datetime.strptime(deadline_str, "%Y-%m-%d")
            print(f"DEBUG: Successfully parsed date: {deadline_date}")
        except ValueError as e:
            print(f"DEBUG: Date parsing failed! Error: {e}")
            deadline_date = None
    else:
        print("DEBUG: No deadline provided (or empty string).")

    new_task = Task(
        title=title,
        priority=priority,
        deadline=deadline_date
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    print(f"DEBUG: Task saved to DB with Deadline: {new_task.deadline}")
    return new_task

def get_all_tasks(db):
    return db.query(Task).all()

def complete_task(db, task_id):
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        task.completed = True
        task.completed_at = datetime.now(timezone.utc)
        db.commit()

def delete_task_by_id(db, task_id):
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        db.delete(task)
        db.commit()
        return True
    return False