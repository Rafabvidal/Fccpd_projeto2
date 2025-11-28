import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)

SERVICE_A_URL = os.getenv("SERVICE_A_URL", "http://service-a:5000/users")

@app.route("/")
def index():
    try:
        resp = requests.get(SERVICE_A_URL, timeout=5)
        resp.raise_for_status()
        users = resp.json()
    except Exception as e:
        return jsonify({
            "erro": "Falha ao comunicar com o Microsserviço A",
            "detalhes": str(e)
        }), 500

    mensagens = []
    for u in users:
        nome = u.get("nome", "Usuário sem nome")
        ativo_desde = u.get("ativo_desde", "data desconhecida")
        mensagens.append(f"Usuário {nome} ativo desde {ativo_desde}.")

    return jsonify({
        "mensagem": "Microsserviço B - consumidores de usuários do serviço A",
        "frases": mensagens
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
