import sqlite3

conn = sqlite3.connect("data/chatbot.db")

cursor = conn.execute("""
    SELECT id, role, message, timestamp
    FROM chat_history
    ORDER BY id
""")

for row in cursor.fetchall():
    print(row)

conn.close()