from datetime import datetime, timedelta, timezone
from sqlalchemy import desc, func
from database.models import GameState, Task

def get_game_state(db):
    state = db.query(GameState).first()
    if not state:
        state = GameState()
        db.add(state)
        db.commit()
        db.refresh(state)
    return state

def add_xp(db, xp):
    state = get_game_state(db)
    state.xp += xp

    if state.xp >= state.level * 100:
        state.level += 1
        state.xp = 0
        state.hp = 100

    db.commit()
    return state

def calculate_streak(db):
    """
    Calculates the number of consecutive days with at least one completed task.
    """
    dates_query = db.query(func.date(Task.completed_at))\
        .filter(Task.completed == True)\
        .distinct()\
        .order_by(desc(func.date(Task.completed_at)))\
        .all()
    
    if not dates_query:
        return 0

    dates = [d[0] for d in dates_query]
    
    today = datetime.now(timezone.utc).date()
    yesterday = today - timedelta(days=1)
    
    last_active_str = dates[0]
    last_active = datetime.strptime(last_active_str, "%Y-%m-%d").date()

    if last_active != today and last_active != yesterday:
        return 0

    streak = 1
    for i in range(len(dates) - 1):
        current_day = datetime.strptime(dates[i], "%Y-%m-%d").date()
        previous_day = datetime.strptime(dates[i+1], "%Y-%m-%d").date()
        
        if (current_day - previous_day).days == 1:
            streak += 1
        else:
            break
            
    return streak