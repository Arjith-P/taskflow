from flask import Flask, jsonify

app = Flask(__name__)

TASKS = [
    {"id": 1, "title": "Set up CI/CD pipeline", "status": "done", "assigned_to": 1},
    {"id": 2, "title": "Write Kubernetes manifests", "status": "in-progress", "assigned_to": 2},
    {"id": 3, "title": "Configure Prometheus", "status": "todo", "assigned_to": 1},
    {"id": 4, "title": "Set up Grafana dashboard", "status": "todo", "assigned_to": 3},
]


@app.route("/tasks")
def get_tasks():
    return jsonify({
        "tasks": TASKS,
        "total": len(TASKS),
        "service": "task-service"
    }), 200


@app.route("/tasks/<int:task_id>")
def get_task(task_id):
    task = next((t for t in TASKS if t["id"] == task_id), None)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    return jsonify(task), 200


@app.route("/health")
def health():
    return jsonify({"service": "task-service", "status": "ok", "version": "1.0.0"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=False)
