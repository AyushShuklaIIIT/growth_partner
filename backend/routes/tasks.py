from flask import Blueprint, request, jsonify
from database.db import SessionLocal
from services.task_service import *

tasks_bp = Blueprint("tasks", __name__)

@tasks_bp.route("/tasks", methods=["GET"])
def get_tasks():
    db = SessionLocal()
    tasks = get_all_tasks(db)
    db.close()

    return jsonify([
        {
            "id": t.id,
            "title": t.title,
            "completed": t.completed,
            "xp": t.xp
        } for t in tasks
    ])


@tasks_bp.route("/tasks", methods=["POST"])
def add_task():
    title = request.json.get("title")
    db = SessionLocal()
    task = create_task(db, title)
    db.close()

    return jsonify({"message": "Task added", "id": task.id})


@tasks_bp.route("/tasks/<int:task_id>/complete", methods=["POST"])
def complete(task_id):
    db = SessionLocal()
    complete_task(db, task_id)
    db.close()

    return jsonify({"message": "Task completed"})
