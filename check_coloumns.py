import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(tasks);")
columns = cursor.fetchall()

for col in columns:
    print(col)

conn.close()
