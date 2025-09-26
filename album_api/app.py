from flask import Flask, jsonify, request, abort
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory store of albums
albums = [
    {"id": 1, "title": "Blue Train", "artist": "John Coltrane", "year": 1957},
    {"id": 2, "title": "Kind of Blue", "artist": "Miles Davis", "year": 1959},
]


def get_next_id():
    return max((a["id"] for a in albums), default=0) + 1


@app.route("/albums", methods=["GET"])
def list_albums():
    return jsonify(albums)


@app.route("/albums/<int:album_id>", methods=["GET"])
def get_album(album_id):
    for a in albums:
        if a["id"] == album_id:
            return jsonify(a)
    abort(404)


@app.route("/albums", methods=["POST"])
def create_album():
    data = request.get_json() or {}
    if not data.get("title") or not data.get("artist"):
        return jsonify({"error": "title and artist required"}), 400
    new = {
        "id": get_next_id(),
        "title": data["title"],
        "artist": data["artist"],
        "year": data.get("year"),
    }
    albums.append(new)
    return jsonify(new), 201


@app.route("/albums/<int:album_id>", methods=["PUT"])
def update_album(album_id):
    data = request.get_json() or {}
    for a in albums:
        if a["id"] == album_id:
            a.update({k: v for k, v in data.items() if k in {"title", "artist", "year"}})
            return jsonify(a)
    abort(404)


@app.route("/albums/<int:album_id>", methods=["DELETE"])
def delete_album(album_id):
    global albums
    before = len(albums)
    albums = [a for a in albums if a["id"] != album_id]
    if len(albums) == before:
        abort(404)
    return "", 204


if __name__ == "__main__":
    app.run(port=3000, debug=True)
