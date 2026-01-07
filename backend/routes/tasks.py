from flask import Blueprint, request, jsonify
from database.db import SessionLocal
from services.task_service import create_task, get_all_tasks, complete_task, delete_task_by_id
from services.game_engine import add_xp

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
            "xp": t.xp,
            "priority": t.priority,
            "deadline": t.deadline.isoformat() if t.deadline else None 
        } for t in tasks
    ])

@tasks_bp.route("/tasks", methods=["POST"])
def add_task():
    data = request.json 
    
    title = data.get("title")
    priority = data.get("priority", "Medium")
    deadline = data.get("deadline")

    if not title:
        return jsonify({"error": "Title is required"}), 400

    db = SessionLocal()
    
    task = create_task(db, title, priority, deadline)
    
    db.close()

    return jsonify({"message": "Task added", "id": task.id})

@tasks_bp.route("/tasks/<int:task_id>/complete", methods=["POST"])
def complete(task_id):
    db = SessionLocal()
    complete_task(db, task_id)
    new_state = add_xp(db, 10)
    
    db.close()
    return jsonify({
        "message": "Task completed",
        "earned_xp": 10,
        "total_xp": new_state.xp,
        "level": new_state.level,
        "hp": new_state.hp
    })

@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task_route(task_id):
    db = SessionLocal()
    success = delete_task_by_id(db, task_id)
    db.close()
    if success:
        return jsonify({"message": "Task deleted"}), 200
    return jsonify({"error": "Not found"}), 404