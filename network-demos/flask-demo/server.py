# app.py
from flask import Flask, request, jsonify
app = Flask(__name__)

# In-memory storage for the last temperature value
last_temperature_value = 0 

# Read (GET)
@app.get("/temperature")
def get_temp():
    global last_temperature_value
    print("Last Temperature Value:", last_temperature_value)
    return jsonify({"temperature": last_temperature_value})

# Create (POST)
@app.post("/temperature")
def set_temp():
    global last_temperature_value
    data = request.get_json() or {}
    # pretend we saved it…
    last_temperature_value = data.get("temperature", 0)
    return jsonify({"ok": True, "saved": data}), 201

# Update (PUT)
@app.put("/device/<dev_id>")
def update_device(dev_id):
    print("Current Device ID:", dev_id) 
    return jsonify({"ok": True, "device": dev_id})

# Delete (DELETE)
@app.delete("/device/<dev_id>")
def delete_device(dev_id):
    return "", 204

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)  # http://127.0.0.1:5000

# curl http://127.0.0.1:5000/temperature
# curl -X POST http://127.0.0.1:5000/temperature -H 'Content-Type: application/json' -d '{"temperature":25}'
