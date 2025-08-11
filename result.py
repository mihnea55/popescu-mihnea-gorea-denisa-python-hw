import sqlite3
import json

DB_FILE = "requests.db"

def read_requests(limit=5):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT id, operation, args, result FROM requests ORDER BY id DESC LIMIT ?", (limit,))
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        id_, op, args, result = row
        print(f"[#{id_}] {op}({json.loads(args)}) = {result}")

if __name__ == "__main__":
    read_requests()
