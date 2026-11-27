import json
import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allows requests from the Express frontend

DATA_FILE = os.path.join(os.path.dirname(__file__), "users.json")


def read_users():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def write_users(users):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2)


@app.route("/")
def load():
    return jsonify({"message": "Flask backend is running"})

@app.route("/api/version", methods=["GET"])
def get_version():
    return jsonify({"new vesrion comming soon": "1.1.0"}), 200

@app.route("/api/user", methods=["GET", "POST"])
def handle_users():
    if request.method == "POST":
        data = request.get_json(silent=True)
        if not data or not data.get("name") or data.get("age") is None:
            return jsonify({"error": "Both 'name' and 'age' are required"}), 400

        users = read_users()
        new_user = {
            "name": str(data["name"]).strip(),
            "age": int(data["age"])
        }
        users.append(new_user)
        write_users(users)

        return jsonify({"message": "User saved", "user": new_user}), 201

    # GET request: return all stored users
    users = read_users()
    return jsonify(users), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
