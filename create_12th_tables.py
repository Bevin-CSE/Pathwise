import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# CSE
cursor.execute("""
CREATE TABLE twelfth_cse (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    first_name TEXT,
    last_name TEXT,
    dob TEXT,
    age INTEGER,
    school_name TEXT,

    tamil INTEGER,
    english INTEGER,
    maths INTEGER,
    physics INTEGER,
    chemistry INTEGER,
    computer_science INTEGER,

    total INTEGER,
    percentage REAL,
    cutoff REAL
)
""")

# BIO
cursor.execute("""
CREATE TABLE twelfth_bio (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    
    first_name TEXT,
    last_name TEXT,
    dob TEXT,
    age INTEGER,
    school_name TEXT,

    tamil INTEGER,
    english INTEGER,
    maths INTEGER,
    physics INTEGER,
    chemistry INTEGER,
    biology INTEGER,

    total INTEGER,
    percentage REAL,
    cutoff REAL
)
""")

# COMMERCE
cursor.execute("""
CREATE TABLE twelfth_commerce (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    first_name TEXT,
    last_name TEXT,
    dob TEXT,
    age INTEGER,
    school_name TEXT,

    tamil INTEGER,
    english INTEGER,
    commerce INTEGER,
    accountancy INTEGER,
    economics INTEGER,
    computer_applications INTEGER,

    total INTEGER,
    percentage REAL
)
""")

# BUSINESS MATHS
cursor.execute("""
CREATE TABLE twelfth_bm (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    first_name TEXT,
    last_name TEXT,
    dob TEXT,
    age INTEGER,
    school_name TEXT,

    tamil INTEGER,
    english INTEGER,
    economics INTEGER,
    statistics INTEGER,
    business_maths INTEGER,
    accountancy INTEGER,

    total INTEGER,
    percentage REAL
)
""")

conn.commit()
conn.close()

print("New 12th tables created successfully!")