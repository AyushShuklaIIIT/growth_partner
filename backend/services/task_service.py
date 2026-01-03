from database.models import Task

def create_task(db, title):
    task = Task(title=title)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def get_all_tasks(db):
    return db.query(Task).all()

def complete_task(db, task_id):
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        task.completed = True
        db.commit()
