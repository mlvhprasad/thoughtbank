
import sqlite3

DATABASE_PATH = "data/thoughtbank.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_tables():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

def create_note(title, content):
    connection = get_connection()

    cursor = connection.execute(
        "INSERT INTO notes (title, content) VALUES (?, ?)",
        (title, content)
    )

    connection.commit()
    note_id = cursor.lastrowid
    connection.close()

    return note_id


def get_all_notes():
    connection = get_connection()

    notes = connection.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return [dict(note) for note in notes]
def get_note_by_id(note_id):
    connection = get_connection()

    note = connection.execute(
        "SELECT * FROM notes WHERE id = ?",
        (note_id,)
    ).fetchone()

    connection.close()

    return dict(note) if note else None

def update_note(note_id, title, content):
    connection = get_connection()

    cursor = connection.execute(
        """
        UPDATE notes
        SET title = ?, content = ?
        WHERE id = ?
        """,
        (title, content, note_id)
    )

    connection.commit()
    updated = cursor.rowcount > 0
    connection.close()

    return updated


def delete_note(note_id):
    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )

    connection.commit()
    deleted = cursor.rowcount > 0
    connection.close()

    return deleted
