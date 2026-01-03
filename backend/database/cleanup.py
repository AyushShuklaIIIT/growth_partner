from datetime import datetime, timedelta
from .db import SessionLocal
from .models import Task

def cleanup_old_tasks():
    db = SessionLocal()
    cutoff = datetime.utcnow() - timedelta(days=30)

    db.query(Task).filter(Task.created_at < cutoff).delete()
    db.commit()
    db.close()
