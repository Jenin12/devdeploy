
from flask import Flask, jsonify

app = Flask(__name__)

# Notes stored in memory
notes = [
    "Learn Python",
    "Learn Git and GitHub",
    "Learn Docker"
]

# Route 1: Home
@app.route("/")
def home():
    return "Welcome to DevDeploy!"

# Route 2: Get Notes
@app.route("/notes")
def get_notes():
    return jsonify(notes)

# Route 3: Health Check
@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)
