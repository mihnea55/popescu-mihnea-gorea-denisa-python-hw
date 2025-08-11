import sqlite3
import os
import json

DB_FILE = "requests.db"

def init_db():
    if not os.path.exists(DB_FILE):
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                operation TEXT,
                args TEXT,
                result TEXT
            )
        ''')
        conn.commit()
        conn.close()

def log_request(operation: str, args: list, result):
    init_db()
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO requests (operation, args, result) VALUES (?, ?, ?)",
        (operation, json.dumps(args), str(result))
    )
    conn.commit()
    conn.close()


def get_last_requests(limit=10):
    init_db()
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT id, operation, args, result FROM requests ORDER BY id DESC LIMIT ?", (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [
        {
            "id": row[0],
            "operation": row[1],
            "args": json.loads(row[2]),
            "result": row[3]
        }
        for row in rows
    ]
