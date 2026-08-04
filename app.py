from flask import Flask, jsonify, request

app = Flask(__name__)

ITEMS = []


@app.get("/api/items")
def list_items():
    return jsonify(ITEMS)


@app.post("/api/items")
def create_item():
    data = request.get_json()
    if not data or "name" not in data:
        return jsonify({"error": "name is required"}), 400
    item = {"id": len(ITEMS) + 1, "name": data["name"]}
    ITEMS.append(item)
    return jsonify(item), 201


@app.get("/api/items/<int:item_id>")
def get_item(item_id):
    for item in ITEMS:
        if item["id"] == item_id:
            return jsonify(item)
    return jsonify({"error": "item not found"}), 404


@app.delete("/api/items/<int:item_id>")
def delete_item(item_id):
    for index, item in enumerate(ITEMS):
        if item["id"] == item_id:
            removed = ITEMS.pop(index)
            return jsonify(removed)
    return jsonify({"error": "item not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
