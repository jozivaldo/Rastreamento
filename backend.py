from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder="static")
CORS(app)

posicoes = {}

@app.route("/")
def index():
    return send_from_directory("static", "display.html")

@app.route("/rastrear")
def rastrear():
    return send_from_directory("static", "rastrear.html")

@app.route("/manifest.json")
def manifest():
    return send_from_directory("static", "manifest.json")

@app.route("/sw.js")
def service_worker():
    return send_from_directory("static", "sw.js")

@app.route("/api/location", methods=["POST"])
def update_location():
    data = request.json
    vehicle_id = data.get("vehicleId")
    lat = data.get("latitude")
    lng = data.get("longitude")
    acc = data.get("accuracy")
    timestamp = data.get("timestamp")

    posicoes[vehicle_id] = {
        "latitude": lat,
        "longitude": lng,
        "accuracy": acc,
        "timestamp": timestamp
    }

    return jsonify({"status": "ok"})

@app.route("/api/location/<vehicle_id>")
def get_location(vehicle_id):
    if vehicle_id in posicoes:
        return jsonify(posicoes[vehicle_id])
    return jsonify({"error": "não encontrado"}), 404

@app.route("/api/vehicles")
def list_vehicles():
    return jsonify(list(posicoes.keys()))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)