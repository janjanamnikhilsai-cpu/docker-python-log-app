from flask import Flask, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)

# Log file path (can be overridden later using env variables)
LOG_FILE = "app.log"


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "running",
        "message": "Python app is up"
    })


@app.route("/log", methods=["POST"])
def write_log():
    data = request.get_json()
    message = data.get("message", "no message")

    log_entry = f"{datetime.now()} - {message}\n"

    with open(LOG_FILE, "a") as f:
        f.write(log_entry)

    return jsonify({"result": "log written"})


@app.route("/logs", methods=["GET"])
def read_logs():
    if not os.path.exists(LOG_FILE):
        return jsonify({"logs": []})

    with open(LOG_FILE, "r") as f:
        logs = f.readlines()

    return jsonify({"logs": logs})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
