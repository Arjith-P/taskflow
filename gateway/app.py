import requests
from flask import Flask, jsonify

app = Flask(__name__)

TASK_SERVICE_URL = "http://task-service:5001"
USER_SERVICE_URL = "http://user-service:5002"


@app.route("/")
def index():
    return jsonify({"service": "gateway", "status": "ok"})


@app.route("/health")
def health():
    return jsonify({"service": "gateway", "status": "ok", "version": "1.0.0"})


@app.route("/tasks")
def get_tasks():
    response = requests.get(f"{TASK_SERVICE_URL}/tasks")
    return jsonify(response.json()), response.status_code


@app.route("/users")
def get_users():
    response = requests.get(f"{USER_SERVICE_URL}/users")
    return jsonify(response.json()), response.status_code


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
