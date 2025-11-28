from flask import Flask, jsonify

app = Flask(__name__)

USERS = [
    {"id": 1, "nome": "Ana", "ativo_desde": "2021-01-15"},
    {"id": 2, "nome": "Laura", "ativo_desde": "2022-03-10"},
    {"id": 3, "nome": "Rafaela", "ativo_desde": "2020-07-01"},
]

@app.route("/")
def index():
    return jsonify({"mensagem": "Microsserviço A - API de Usuários"}), 200

@app.route("/users")
def get_users():
      return jsonify(USERS), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
