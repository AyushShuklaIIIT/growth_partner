from datetime import datetime, timedelta, timezone
from sqlalchemy import func
from database.models import Task

def get_analytics_data(db):
    now = datetime.now(timezone.utc)
    total_tasks = db.query(Task).count()
    completed_count = db.query(Task).filter(Task.completed == True).count()

    skipped_count = db.query(Task).filter(
        Task.completed == False, 
        Task.deadline != None,
        Task.deadline < now
    ).count()

    active_pending_count = total_tasks - completed_count - skipped_count
    
    if active_pending_count < 0:
        active_pending_count = 0

    today = now.date()
    dates = []
    counts = []

    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        
        daily_count = db.query(Task).filter(
            func.date(Task.completed_at) == day
        ).count()
        
        dates.append(day.strftime("%a"))
        counts.append(daily_count)

    return {
        "doughnut": [completed_count, active_pending_count, skipped_count],
        "line_graph": {
            "labels": dates,
            "data": counts
        }
    }