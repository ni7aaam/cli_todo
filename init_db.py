import sqlite3

# Connect to your database (it will create todo.db if it doesn’t exist)
conn = sqlite3.connect("todo.db")
cur = conn.cursor()

# Create the tasks table
cur.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    completed BOOLEAN NOT NULL DEFAULT 0
)
""")

conn.commit()
conn.close()

print("✅ Database and tasks table created successfully!")
