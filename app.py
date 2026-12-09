from flask import Flask, request, jsonify, render_template
import sqlite3
from pathlib import Path

app = Flask(__name__)

# Store database in the project folder
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "notes.db"


# Database connection
def get_db():
    conn = sqlite3.connect(str(DATABASE))
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


# Initialize database when application starts
create_table()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# CREATE - Save a note
@app.route("/notes", methods=["POST"])
def save_note():
    data = request.get_json(silent=True) or {}
    note = data.get("text", "").strip()

    if not note:
        return jsonify({"error": "Note cannot be empty"}), 400

    conn = get_db()

    conn.execute(
        "INSERT INTO notes (text) VALUES (?)",
        (note,)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Note saved successfully"}), 201


# READ - Get all notes
@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db()

    notes = conn.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return jsonify([dict(note) for note in notes])


# UPDATE - Edit a note
@app.route("/notes/<int:note_id>", methods=["PUT"])
def update_note(note_id):
    data = request.get_json(silent=True) or {}
    note = data.get("text", "").strip()

    if not note:
        return jsonify({"error": "Note cannot be empty"}), 400

    conn = get_db()

    cursor = conn.execute(
        "UPDATE notes SET text = ? WHERE id = ?",
        (note, note_id)
    )

    updated = cursor.rowcount
    conn.commit()
    conn.close()

    if updated == 0:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Note updated successfully"})


# DELETE - Delete a note
@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    conn = get_db()

    cursor = conn.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )

    deleted = cursor.rowcount
    conn.commit()
    conn.close()

    if deleted == 0:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Note deleted successfully"})


# Run locally
if __name__ == "__main__":
    app.run(debug=True)