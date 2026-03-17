from flask import Flask, render_template, request, jsonify
from cs50 import SQL

# Initialize Flask
app = Flask(__name__)
db = SQL("sqlite:///lifelist.db")

# Load notes, checklist items, and labels
@app.route("/")
def index():
    # Pull priority for notes and checklist items, and associate labels with note_id
    notes = db.execute("SELECT * FROM notes ORDER BY priority ASC")
    checklist = db.execute("SELECT * FROM checklist_items ORDER BY priority ASC")
    labels = db.execute("SELECT labels.name, note_labels.note_id FROM labels JOIN note_labels ON labels.id = note_labels.label_id")

    # Group items by note - this version was mostly my doing.
    # ChatGPT advised that I had to initialize a list inside the dictionary because if the key doesn't exist I'd get a KeyError
    checklist_by_note = {}
    for item in checklist:
        note_id = item["note_id"]
        if note_id not in checklist_by_note:
            checklist_by_note[note_id] = []
        checklist_by_note[note_id].append(item)

    # Used setdefault that I learned during ChatGPT review of code.
    # It suggested that setdefault is cleaner because it defaults to [] instead of making you write an if statement
    labels_by_note = {}
    for label in labels:
        note_id = label["note_id"]
        labels_by_note.setdefault(note_id, []).append(label)

    # Render index.html with organized data
    return render_template("index.html", notes=notes, checklist_by_note=checklist_by_note, labels_by_note=labels_by_note)


# Save updated priorities for notes and items after sorting
@app.route("/update_order", methods=["POST"])
def update_order():
    data = request.get_json()

    # Learned details on get method from ChatGPT
    for note in data.get("notes", []):
        note_id = note.get("id")
        priority = note.get("priority")
        if note_id is not None and priority is not None:
            db.execute("UPDATE notes SET priority = ? WHERE id = ?", priority, note_id)

    for item in data.get("checklist_items", []):
        item_id = item.get("id")
        note_id = item.get("note_id")
        priority = item.get("priority")

        if item_id is not None and note_id is not None and priority is not None:
            db.execute("UPDATE checklist_items SET priority = ? WHERE id = ? AND note_id = ?", priority, item_id, note_id)

    return jsonify({"success": True}), 200

# Add a new note to the SQLite
@app.route("/add_note", methods=["POST"])
def add_note():
    data = request.get_json()
    title = data.get("title", "").strip()
    content = data.get("content", "").strip()

    if not title and not content:
        return jsonify({"error": "Empty note"}), 400

    # Get the current max priority to append new note last - ChatGPT helped here
    max_priority = db.execute("SELECT MAX(priority) as max FROM notes")[0]["max"] or 0

    db.execute("INSERT INTO notes (title, content, priority) VALUES (?, ?, ?)", title, content, max_priority + 1)

    return jsonify({"success": True}), 200

# Add a new checklist item to a note
@app.route("/add_checklist_item", methods=["POST"])
def add_checklist_item():
    data = request.get_json()
    note_id = data.get("note_id")
    content = data.get("content")

    if not note_id or not content:
        return jsonify({"error": "Missing input"}), 400

    # Both Max and indexing into it were from ChatGPT assistance
    max_priority = db.execute("SELECT MAX(priority) as max FROM checklist_items WHERE note_id = ?", note_id)[0]["max"] or 0

    db.execute("INSERT INTO checklist_items (note_id, content, priority) VALUES (?, ?, ?)", note_id, content, max_priority + 1)

    return jsonify({"success": True}), 200

# Delete a note from the database
@app.route("/delete_note", methods=["POST"])
def delete_note():
    data = request.get_json()
    note_id = data.get("id")

    if not note_id:
        return jsonify({"error": "Missing note ID"}), 400

    db.execute("DELETE FROM notes WHERE id = ?", note_id)

    return jsonify({"success": True}), 200

# Delete a checklist item from database
@app.route("/delete_checklist_item", methods=["POST"])
def delete_checklist_item():
    data = request.get_json()
    item_id = data.get("id")

    if not item_id:
        return jsonify({"error": "Missing item ID"}), 400

    db.execute("DELETE FROM checklist_items WHERE id = ?", item_id)

    return jsonify({"success": True}), 200


# Toggle a checklist item's checked status
@app.route("/toggle_check", methods=["POST"])
def toggle_check():
    data = request.get_json()
    item_id = data.get("id")
    checked = data.get("checked")

    if item_id is None:
        return jsonify({"error": "Missing item ID"}), 400

    db.execute("UPDATE checklist_items SET checked = ? WHERE id = ?", int(checked), item_id)

    return jsonify({"success": True})


# Add a label no a note
@app.route("/add_label", methods=["POST"])
def add_label():
    data = request.get_json()
    note_id = data.get("note_id")
    label_name = data.get("label").strip()

    if not note_id or not label_name:
        return jsonify({"error": "Missing input"}), 400

    # Make sure label exists or is created
    label = db.execute("SELECT id FROM labels WHERE name = ?", label_name)
    if not label:
        db.execute("INSERT INTO labels (name) VALUES (?)", label_name)
        label = db.execute("SELECT id FROM labels WHERE name = ?", label_name)

    label_id = label[0]["id"]
    # Link label to note
    db.execute("INSERT OR IGNORE INTO note_labels (note_id, label_id) VALUES (?, ?)", note_id, label_id)

    return jsonify({"success": True}), 200


# Remove a label from a note
@app.route("/remove_label", methods=["POST"])
def remove_label():
    data = request.get_json()
    note_id = data.get("note_id")
    label_name = data.get("label").strip()

    if not note_id or not label_name:
        return jsonify({"error": "Missing input"}), 400

    label = db.execute("SELECT id FROM labels WHERE name = ?", label_name)
    if not label:
        return jsonify({"error": "label not found"}), 404

    label_id = label[0]["id"]

    db.execute("DELETE FROM note_labels WHERE note_id = ? AND label_id = ?", note_id, label_id)

    return jsonify({"success": True}), 200


# Return notes that match a label name
@app.route("/filter_notes/<label_name>")
def filter_notes(label_name):
    notes = db.execute("""SELECT DISTINCT notes.* FROM notes
                       JOIN note_labels ON notes.id = note_labels.note_id JOIN labels on labels.id = note_labels.label_id WHERE labels.name = ? ORDER BY notes.priority ASC""", label_name)

    return jsonify({"notes": notes})
