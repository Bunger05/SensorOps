from flask import Flask, request, jsonify
import socket

app = Flask(__name__)
readings = []

@app.route("/data", methods=["POST"])
def receive_data():
    data = request.get_json()
    readings.append(data)
    print("Received:", data, flush=True)
    return jsonify({"status": "success"}), 200

@app.route("/data", methods=["GET"])
def get_data():
    return jsonify(readings)

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "hostname": socket.gethostname()
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
