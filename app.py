"""Simple Flask webapp — Crucible E2E sandbox."""
from flask import Flask, jsonify, request

app = Flask(__name__)

_items: list[dict] = []


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/items", methods=["GET"])
def list_items():
    return jsonify(_items)


@app.route("/items", methods=["POST"])
def create_item():
    data = request.get_json(force=True)
    if not data or not data.get("name"):
        return jsonify({"error": "name required"}), 400
    item = {"id": len(_items) + 1, "name": data["name"]}
    _items.append(item)
    return jsonify(item), 201


if __name__ == "__main__":
    app.run(debug=True)
