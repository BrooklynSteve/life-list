CREATE TABLE checklist_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    note_id INTEGER NOT NULL,
    content TEXT NOT NULL,
    checked BOOLEAN DEFAULT 0,
    priority INTEGER NOT NULL,
    FOREIGN KEY (note_id) REFERENCES notes(id) on DELETE CASCADE
);
