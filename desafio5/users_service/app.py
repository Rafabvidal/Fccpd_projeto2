from flask import Flask, jsonify

app = Flask(__name__)

USERS = [
    {"id": 1, "nome": "Ana Silva", "email": "ana@example.com"},
    {"id": 2, "nome": "Bruno Souza", "email": "bruno@example.com"},
    {"id": 3, "nome": "Carla Lima", "email": "carla@example.com"},
]

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(USERS), 200

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "users_service"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)