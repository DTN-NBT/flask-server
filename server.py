from flask import Flask, request, jsonify

app = Flask(__name__)

connected_devices = []

from datetime import datetime

@app.route("/register_device", methods=["POST"])
def register_device():
    data = request.json
    data["last_seen"] = datetime.utcnow().isoformat()

    # נבדוק אם המכשיר כבר קיים לפי שם המכשיר
    existing_device = next((d for d in devices if d["Device Name"] == data["Device Name"]), None)

    if existing_device:
        existing_device.update(data)
        print("🔄 Device updated:", data["Device Name"])
    else:
        devices.append(data)
        print("✅ New device registered:", data["Device Name"])

    return jsonify({"status": "registered"}), 200


@app.route('/devices', methods=['GET'])
def get_devices():
    return jsonify(connected_devices)

@app.route("/")
def home():
    return "🌍 Flask Server is Live!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050)

