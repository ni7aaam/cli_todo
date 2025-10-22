import sqlite3

db_path = "tasks.db"  # change if your DB file is named differently

conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Add column if not exists (SQLite doesn't support IF NOT EXISTS for ALTER, so check pragma)
cols = [c[1] for c in cur.execute("PRAGMA table_info(tasks)").fetchall()]
if "status" not in cols:
    cur.execute("ALTER TABLE tasks ADD COLUMN status TEXT")
    conn.commit()
    # set existing rows to 'pending'
    cur.execute("UPDATE tasks SET status = 'pending' WHERE status IS NULL")
    conn.commit()
    print("Added status column and set existing rows to 'pending'.")
else:
    print("status column already exists.")

conn.close()
