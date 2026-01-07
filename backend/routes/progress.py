from flask import Blueprint, jsonify
from database.db import SessionLocal
from services.progress_service import get_analytics_data

progress_bp = Blueprint("progress", __name__)

@progress_bp.route("/analytics", methods=["GET"])
def analytics():
    db = SessionLocal()
    data = get_analytics_data(db)
    db.close()

    return jsonify(data)
