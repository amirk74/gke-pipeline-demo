from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "service": "backend",
        "status": "running",
        "message": "Backend is running from pipeline deployment"
    })

@app.route("/healthz")
def healthz():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
# backend trigger test Wed Apr 29 04:18:17 PM UTC 2026
# backend trigger test Wed Apr 29 04:27:14 PM UTC 2026
