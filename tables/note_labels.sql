CREATE TABLE note_labels (
    note_id INTEGER NOT NULL,
    label_id INTEGER NOT NULL,
    FOREIGN KEY (note_id) REFERENCES notes(id) on DELETE CASCADE,
    FOREIGN KEY (label_id) REFERENCES labels(id) ON DELETE CASCADE,
    PRIMARY KEY (note_id, label_id)
);
