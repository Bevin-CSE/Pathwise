import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS student_marks(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    tamil INTEGER,
    english INTEGER,
    maths INTEGER,
    science INTEGER,
    social INTEGER,
    total INTEGER
)
""")

conn.commit()
conn.close()

print("Student Marks Table Created Successfully!")