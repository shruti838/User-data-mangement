import sqlite3
import os

DB_PATH = "app.db"   # same file your app created

if not os.path.exists(DB_PATH):
    print(f"Database not found at {DB_PATH}. Run your app first to create it.")
    raise SystemExit

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
cur = conn.cursor()

# show tables
cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = [r["name"] for r in cur.fetchall()]
print("Tables:", tables)
print()

# fetch users
cur.execute("SELECT * FROM users ORDER BY id;")
rows = cur.fetchall()
if not rows:
    print("No users in the users table.")
else:
    print(f"{'id':<4} {'name':<20} {'email'} {'role'} {'phone'} {'city'} {'country'}")
    print("-"*50)
    for r in rows:
        print(f"{r['id']:<4} {r['name']:<20} {r['email']} {r['role']} {r['phone']} {r['city']} {r['country']}")

conn.close()
