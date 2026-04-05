from flask import Flask, jsonify

app = Flask(__name__)

USERS = [
    {"id": 1, "name": "Arjith", "email": "arjith@taskflow.com", "role": "admin"},
    {"id": 2, "name": "Kumar", "email": "kumar@taskflow.com", "role": "developer"},
    {"id": 3, "name": "Priya", "email": "priya@taskflow.com", "role": "developer"},
]


@app.route("/users")
def get_users():
    return jsonify({
        "users": USERS,
        "total": len(USERS),
        "service": "user-service"
    }), 200


@app.route("/users/<int:user_id>")
def get_user(user_id):
    user = next((u for u in USERS if u["id"] == user_id), None)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user), 200


@app.route("/health")
def health():
    return jsonify({"service": "user-service", "status": "ok", "version": "1.0.0"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=False)
