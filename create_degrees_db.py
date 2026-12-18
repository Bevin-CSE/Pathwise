import sqlite3

conn = sqlite3.connect("datasets12/degrees.db")
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS degrees(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    stream TEXT,
    degree TEXT,

    min_cutoff REAL,
    max_cutoff REAL,

    min_percentage REAL,
    max_percentage REAL

)
""")
cursor.execute("DELETE FROM degrees")

# ==========================
# CSE
# ==========================
cursor.executemany("""
INSERT INTO degrees
(stream, degree, min_cutoff, max_cutoff)
VALUES (?, ?, ?, ?)
""", [
    ("CSE","BE Computer Science",195,200),
    ("CSE","BE Information Technology",190,194.99),
    ("CSE","B.Tech Artificial Intelligence & Data Science",185,189.99),
    ("CSE","B.Tech Artificial Intelligence & Machine Learning",180,184.99),
    ("CSE","BE Electronics and Communication",170,179.99),
    ("CSE","BE Electrical and Electronics",160,169.99),
    ("CSE","B.Tech Cyber Security",150,159.99),
    ("CSE","B.Tech Information Security",140,149.99)
])

# ==========================
# BIO
# ==========================
cursor.executemany("""
INSERT INTO degrees
(stream, degree, min_cutoff, max_cutoff)
VALUES (?, ?, ?, ?)
""", [
    ("BIO","MBBS",198,200),

    ("BIO","BDS",190,200),

    ("BIO","BAMS",180,200),

    ("BIO","BHMS",180,200),

    ("BIO","BPT",170,200),

    ("BIO","B.Sc Nursing",170,200),

    ("BIO","B.Pharm",170,200),

    ("BIO","Biotechnology",160,200)
])

# ==========================
# COMMERCE
# ==========================
cursor.executemany("""
INSERT INTO degrees
(stream, degree, min_percentage, max_percentage)
VALUES (?, ?, ?, ?)
""", [
    ("COMMERCE","CA",95,100),
    ("COMMERCE","CS",90,100),
    ("COMMERCE","CMA",85,100),
    ("COMMERCE","B.Com",70,100),
    ("COMMERCE","B.Com CA",65,100),
    ("COMMERCE","BBA",60,100),
    ("COMMERCE","BCA",50,100)
])

# ==========================
# BM
# ==========================
cursor.executemany("""
INSERT INTO degrees
(stream, degree, min_percentage, max_percentage)
VALUES (?, ?, ?, ?)
""", [
    ("BM","Data Science",90,100),
    ("BM","Actuarial Science",85,100),
    ("BM","B.Sc Statistics",70,100),
    ("BM","B.Sc Mathematics",60,100),
    ("BM","Economics",55,100),
    ("BM","BCA",50,100),
    ("BM","B.Com",50,100)
])

conn.commit()
conn.close()

print("degrees.db created successfully!")