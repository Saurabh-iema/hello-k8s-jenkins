from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return (
        "<!doctype html><html><head><title>Hello Kubernetes</title></head>"
        "<body style='font-family:Arial,sans-serif;text-align:center;padding:4rem'>"
        "<h1>Hello from Kubernetes!</h1>"
        "<p>GitHub → Jenkins → Docker Hub → Minikube</p>"
        "</body></html>"
    )

@app.get("/health")
def health():
    return jsonify(status="ok"), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
