from flask import Flask, jsonify

app = Flask(__name__)

notes = [
    {"id": 1, "title": "Learn Git"},
    {"id": 2, "title": "Build a Flask application"},
    {"id": 3, "title": "Containerise with Docker"},
    {"id": 4, "title": "Learn CI/CD"}
]

@app.route("/")
def home():
    return "Welcome to DevDeploy by Emmanuel Odewale!"

@app.route("/notes")
def get_notes():
    return jsonify(notes)

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)