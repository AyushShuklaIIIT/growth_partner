from flask import Blueprint, jsonify
from database.db import SessionLocal
from database.models import Task
from services.progress_service import calculate_progress

progress_bp = Blueprint("progress", __name__)

@progress_bp.route("/progress", methods=["GET"])
def progress():
    db = SessionLocal()
    tasks = db.query(Task).all()
    value = calculate_progress(tasks)
    db.close()

    return jsonify({"progress": value})
