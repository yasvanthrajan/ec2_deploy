from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson.objectid import ObjectId
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# DB Connection
client = MongoClient(os.getenv("MONGO_URI"))
db = client["notesDB"]
notes = db["notes"]

# Home route
@app.route("/")
def home():
    return "Notes API Running 🚀"

# ➕ Add Note
@app.route("/add-note", methods=["POST"])
def add_note():
    data = request.get_json()
    print("DATA RECEIVED:", data)  # 👈 ADD THIS

    if not data:
        return jsonify({"error": "No JSON received"}), 400

    note = {
        "title": data["title"],
        "content": data["content"]
    }

    result = notes.insert_one(note)

    return jsonify({
        "message": "Note added successfully",
        "id": str(result.inserted_id)
    })

# 📋 Get All Notes
@app.route("/notes", methods=["GET"])
def get_notes():
    all_notes = []

    for note in notes.find():
        all_notes.append({
            "_id": str(note["_id"]),
            "title": note.get("title", ""),
            "content": note.get("content", "")
        })

    return jsonify(all_notes)


# ❌ Delete Note
@app.route("/delete-note/<id>", methods=["DELETE"])
def delete_note(id):
    try:
        result = notes.delete_one({"_id": ObjectId(id)})

        if result.deleted_count == 0:
            return jsonify({"error": "Note not found"}), 404

        return jsonify({"message": "Note deleted successfully"})

    except Exception as e:
        return jsonify({"error": "Invalid ID format"}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)