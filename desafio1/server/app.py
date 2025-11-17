from flask import Flask, jsonify
from datetime import datetime
import socket

app = Flask(__name__)

@app.route("/")
def ping():
    return jsonify({
        "message": "Hello from server!",
        "time": datetime.utcnow().isoformat(),
        "host": socket.gethostname()
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
