from flask import Flask, jsonify
import os
from datetime import datetime, timezone

app = Flask(__name__)

@app.get("/")
def home():
    return f"""
    <!doctype html><html><head><title>Hello Kubernetes</title></head>
    <body style="font-family:sans-serif;max-width:700px;margin:4rem auto">
    <h1>Hello from Jenkins + Kubernetes!</h1>
    <p>Your GitHub → Jenkins → Docker → Minikube pipeline is working.</p>
    <p>Version: <strong>{os.getenv('APP_VERSION', 'local')}</strong></p>
    <p>Pod: <strong>{os.getenv('HOSTNAME', 'local')}</strong></p>
    </body></html>
    """

@app.get("/health")
def health():
    return jsonify(status="ok", time=datetime.now(timezone.utc).isoformat())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
