import sqlite3
from contextlib import contextmanager
from pathlib import Path


DB_PATH = Path("data/chatbot.db")


@contextmanager
def get_connection():

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    try:
        with conn:  # commits on success, rolls back on error
            yield conn

    finally:
        conn.close()


def create_memory_table():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL DEFAULT 'default',
                user_id TEXT NOT NULL DEFAULT 'default',
                role TEXT NOT NULL,
                message TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Migrate an existing database
        columns = [
            row[1]
            for row in conn.execute("PRAGMA table_info(chat_history)")
        ]

        for column in ("session_id", "user_id"):

            if column not in columns:
                conn.execute(
                    f"ALTER TABLE chat_history ADD COLUMN {column} "
                    "TEXT NOT NULL DEFAULT 'default'"
                )

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_chat_session
            ON chat_history(user_id, session_id, id)
        """)


def save_message(role, message, session_id="default", user_id="default"):

    with get_connection() as conn:

        conn.execute(
            """
            INSERT INTO chat_history (session_id, user_id, role, message)
            VALUES (?, ?, ?, ?)
            """,
            (session_id, user_id, role, message)
        )


def get_chat_history(session_id="default", user_id="default", limit=10):

    with get_connection() as conn:

        history = conn.execute(
            """
            SELECT role, message
            FROM chat_history
            WHERE session_id = ? AND user_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (session_id, user_id, limit)
        ).fetchall()

    # Oldest first
    return history[::-1]


def clear_memory(session_id="default", user_id="default"):

    with get_connection() as conn:

        conn.execute(
            "DELETE FROM chat_history WHERE session_id = ? AND user_id = ?",
            (session_id, user_id)
        )
