
import os
from flask import Flask, jsonify, request
from pymongo import MongoClient
from bson import ObjectId

app = Flask(__name__)

# Database configuration using environment variables
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")

# Connect to MongoDB
client = MongoClient(
    f"mongodb://{DB_USER}:{DB_PASS}@{DB_HOST}:27017/{DB_NAME}?authSource=admin"
)

db = client[DB_NAME]
users = db["users"]


# READ - Get all users
@app.route('/users', methods=['GET'])
def get_users():
    result = []

    for user in users.find():
        result.append({
            "id": str(user["_id"]),
            "name": user["name"],
            "email": user["email"]
        })

    return jsonify(result)

# READ - Get one user by ID
@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    try:
        user = users.find_one({"_id": ObjectId(user_id)})
    except Exception:
        return jsonify({"message": "Invalid user ID"}), 400

    if user is None:
        return jsonify({"message": "User not found"}), 404

    return jsonify({
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"]
    })
# CREATE - Add a new user
@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()

    user = {
        "name": data["name"],
        "email": data["email"]
    }

    result = users.insert_one(user)

    return jsonify({
        "message": "User added",
        "id": str(result.inserted_id)
    }), 201


# UPDATE - Update a user
@app.route('/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()

    try:
        result = users.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {
                "name": data["name"],
                "email": data["email"]
            }}
        )
    except Exception:
        return jsonify({"message": "Invalid user ID"}), 400

    if result.matched_count == 0:
        return jsonify({"message": "User not found"}), 404

    return jsonify({"message": "User updated"})


# DELETE - Delete a user
@app.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    try:
        result = users.delete_one({"_id": ObjectId(user_id)})
    except Exception:
        return jsonify({"message": "Invalid user ID"}), 400

    if result.deleted_count == 0:
        return jsonify({"message": "User not found"}), 404

    return jsonify({"message": "User deleted"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
