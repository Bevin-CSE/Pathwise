import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tenth_details(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_email TEXT,
    full_name TEXT,
    roll_number TEXT,
    completed_class TEXT,
    school_name TEXT,
    dob TEXT,
    tamil INTEGER,
    english INTEGER,
    mathematics INTEGER,
    science INTEGER,
    social_science INTEGER,
    total INTEGER,
    percentage REAL
)
""")

conn.commit()
conn.close()

print("10th Details Table Created Successfully!")