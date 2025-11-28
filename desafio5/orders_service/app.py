from flask import Flask, jsonify

app = Flask(__name__)

ORDERS = [
    {"id": 101, "user_id": 1, "descricao": "Pedido de notebook", "status": "enviado"},
    {"id": 102, "user_id": 2, "descricao": "Pedido de livro", "status": "processando"},
    {"id": 103, "user_id": 1, "descricao": "Pedido de teclado", "status": "entregue"},
]

@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify(ORDERS), 200

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "orders_service"}), 200

if __name__ == "__main__":
    # Porta 5002
    app.run(host="0.0.0.0", port=5002, debug=True)