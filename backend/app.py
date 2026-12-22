import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api")
def api():
    return jsonify({
        "message": os.getenv("APP_MESSAGE", "Hello from Backend!"),
        "secret_configured": bool(os.getenv("APP_SECRET"))
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
