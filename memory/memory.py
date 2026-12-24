
import sqlite3
from pathlib import Path


DB_PATH = Path("data/chatbot.db")


def get_connection():

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DB_PATH)


def create_memory_table():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                message TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_message(role, message):

    with get_connection() as conn:

        conn.execute(
            "INSERT INTO chat_history (role, message) VALUES (?, ?)",
            (role, message)
        )


def get_chat_history(limit=10):

    with get_connection() as conn:

        cursor = conn.execute(
            """
            SELECT role, message
            FROM chat_history
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        )

        history = cursor.fetchall()

    return history[::-1]


def clear_memory():

    with get_connection() as conn:

        conn.execute("DELETE FROM chat_history")
