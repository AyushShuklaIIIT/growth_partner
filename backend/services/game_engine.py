from database.models import GameState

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
