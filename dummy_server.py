from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/users", methods=["GET"])
def get_users():
    return jsonify([{"name": "Dummy User", "email": "dummy@example.com"}]), 200


@app.route("/users", methods=["POST"])
def create_user():
    data = request.json
    return jsonify(data), 201


if __name__ == "__main__":
    app.run(port=5000)
