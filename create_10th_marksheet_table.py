import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tenth_marksheet(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    marksheet_file TEXT
)
""")

conn.commit()
conn.close()

print("10th Marksheet Table Created!")