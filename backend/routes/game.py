from flask import Blueprint, jsonify
from database.db import SessionLocal
from services.game_engine import *

game_bp = Blueprint("game", __name__)

@game_bp.route("/game/state", methods=["GET"])
def game_state():
    db = SessionLocal()
    state = get_game_state(db)
    db.close()

    return jsonify({
        "xp": state.xp,
        "level": state.level,
        "hp": state.hp
    })
