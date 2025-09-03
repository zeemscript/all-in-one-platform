from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    if data.get("req_per_ip", 0) > 100:
        return jsonify({"alert": "Possible DDoS detected"})
    return jsonify({"status": "normal"})

app.run(port=5000)
