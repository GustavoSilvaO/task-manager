from flask import Flask, jsonify, request, abort
from .repository import InMemoryTaskRepository
from .schemas import TaskCreate
from .models import Task
from .config import Config

app = Flask(__name__)
app.config.from_object(Config)
repo = InMemoryTaskRepository()

@app.route('/tasks', methods=['GET'])
def list_tasks():
    tasks = repo.list()
    return jsonify([t.__dict__ for t in tasks]), 200

@app.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json() or {}
    try:
        validated = TaskCreate(**data)
    except Exception as e:
        return jsonify({'error': str(e)}), 400
    task = repo.create(validated.title, validated.description, validated.due_date)
    return jsonify(task.__dict__), 201

@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = repo.get(task_id)
    if not task:
        abort(404)
    return jsonify(task.__dict__), 200

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.get_json() or {}
    updated = repo.update(task_id, **data)
    if not updated:
        abort(404)
    return jsonify(updated.__dict__), 200

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    ok = repo.delete(task_id)
    if not ok:
        abort(404)
    return '', 204

if __name__ == '__main__':
    app.run(debug=True)
