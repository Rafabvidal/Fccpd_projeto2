import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)

USERS_SERVICE_URL = os.getenv("USERS_SERVICE_URL", "http://users_service:5001")
ORDERS_SERVICE_URL = os.getenv("ORDERS_SERVICE_URL", "http://orders_service:5002")


@app.route("/users", methods=["GET"])
def gateway_users():
    try:
        resp = requests.get(f"{USERS_SERVICE_URL}/users", timeout=3)
        resp.raise_for_status()
        return jsonify(resp.json()), resp.status_code
    except requests.RequestException as e:
        return jsonify({"error": "Falha ao consultar users_service", "detail": str(e)}), 502


@app.route("/orders", methods=["GET"])
def gateway_orders():
    try:
        resp = requests.get(f"{ORDERS_SERVICE_URL}/orders", timeout=3)
        resp.raise_for_status()
        return jsonify(resp.json()), resp.status_code
    except requests.RequestException as e:
        return jsonify({"error": "Falha ao consultar orders_service", "detail": str(e)}), 502


@app.route("/summary", methods=["GET"])
def gateway_summary():
    try:
        users_resp = requests.get(f"{USERS_SERVICE_URL}/users", timeout=3)
        orders_resp = requests.get(f"{ORDERS_SERVICE_URL}/orders", timeout=3)
        users_resp.raise_for_status()
        orders_resp.raise_for_status()
    except requests.RequestException as e:
        return jsonify({"error": "Falha ao consultar um dos serviços", "detail": str(e)}), 502

    users = users_resp.json()
    orders = orders_resp.json()

    pedidos_por_usuario = {u["id"]: [] for u in users}
    for o in orders:
        uid = o.get("user_id")
        if uid in pedidos_por_usuario:
            pedidos_por_usuario[uid].append(o)

    resumo = []
    for u in users:
        resumo.append({
            "user": u,
            "orders": pedidos_por_usuario.get(u["id"], [])
        })

    return jsonify(resumo), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "gateway"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
