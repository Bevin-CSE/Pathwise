import sqlite3
import os

os.makedirs("datasets", exist_ok=True)

# ---------- streams.db ----------
conn = sqlite3.connect("datasets/streams.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS streams (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    stream_name TEXT,
    subjects TEXT,
    best_for TEXT
)
""")

cursor.execute("DELETE FROM streams")

streams_data = [
    (
        "Computer Science",
        "Tamil, English, Mathematics, Physics, Chemistry, Computer Science",
        "Students strong in Maths, Science, Logic and Technology"
    ),
    (
        "Biology Maths",
        "Tamil, English, Mathematics, Physics, Chemistry, Biology",
        "Students interested in Medical, Engineering, Research and Science"
    ),
    (
        "Commerce with Computer Applications",
        "Tamil, English, Commerce, Accountancy, Economics, Computer Applications",
        "Students interested in Business, Accounts, Banking, IT and Management"
    ),
    (
        "Business Maths",
        "Tamil, English, Business Maths, Statistics, Accountancy, Economics",
        "Students interested in Finance, Banking, Management and Data-related fields"
    ),
    (
        "Humanities / Arts",
        "Tamil, English, History, Economics, Political Science, Sociology",
        "Students interested in Law, Civil Services, Journalism, Psychology and Social Work"
    )
]

cursor.executemany("""
INSERT INTO streams (stream_name, subjects, best_for)
VALUES (?, ?, ?)
""", streams_data)

conn.commit()
conn.close()


# ---------- careers.db ----------
conn = sqlite3.connect("datasets/careers.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS careers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    stream_name TEXT,
    degrees TEXT,
    career_options TEXT,
    description TEXT
)
""")

cursor.execute("DELETE FROM careers")

careers_data = [
    (
        "Computer Science",
        "B.E CSE, B.Tech IT, BCA, B.Sc Computer Science, B.Sc AI & Data Science",
        "Software Engineer, Data Analyst, AI Engineer, Web Developer, Cybersecurity Analyst",
        "If you choose Computer Science in 11th and 12th, you will learn coding, computers and technology. After 12th, you can choose computer-related degrees and build careers in software, AI, data and IT fields."
    ),
    (
        "Biology Maths",
        "MBBS, BDS, BPT, B.Pharm, B.Sc Nursing, B.Sc Biotechnology, B.E Biomedical",
        "Doctor, Eye Specialist, Heart Specialist, Dentist, Physiotherapist, Pharmacist, Research Scientist",
        "If you choose Biology Maths, you can prepare for medical, paramedical, life science and biomedical careers."
    ),
    (
        "Commerce with Computer Applications",
        "B.Com, B.Com CA, BBA, BCA, CA, CMA, CS",
        "Accountant, Auditor, Tax Consultant, Banking Officer, Business Analyst, Entrepreneur",
        "If you choose Commerce with Computer Applications, you can learn accounts, business and computer basics. This stream supports finance, business and IT-related careers."
    ),
    (
        "Business Maths",
        "B.Com, BBA, B.Sc Statistics, B.Sc Data Science, Economics, MBA",
        "Bank Manager, Financial Analyst, Data Analyst, Business Manager, Investment Analyst",
        "If you choose Business Maths, you can build careers in banking, finance, business, statistics and management."
    ),
    (
        "Humanities / Arts",
        "BA English, BA Economics, BA Political Science, BA Psychology, BSW, LLB",
        "Lawyer, Civil Service Officer, Journalist, Psychologist, Teacher, Social Worker",
        "If you choose Humanities or Arts, you can focus on society, law, communication, psychology and public service careers."
    )
]

cursor.executemany("""
INSERT INTO careers (stream_name, degrees, career_options, description)
VALUES (?, ?, ?, ?)
""", careers_data)

conn.commit()
conn.close()


# ---------- colleges.db ----------
conn = sqlite3.connect("datasets/colleges.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS colleges (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    college_name TEXT,
    location TEXT
)
""")

cursor.execute("DELETE FROM colleges")

colleges_data = [
    ("Engineering", "IIT Madras", "Chennai"),
    ("Engineering", "Anna University", "Chennai"),
    ("Engineering", "Rajalakshmi Engineering College", "Chennai"),
    ("Engineering", "SRM Institute of Science and Technology", "Chennai"),

    ("Medical", "Madras Medical College", "Chennai"),
    ("Medical", "Stanley Medical College", "Chennai"),
    ("Medical", "Christian Medical College", "Vellore"),
    ("Medical", "SRM Medical College", "Chennai"),

    ("Law", "Tamil Nadu Dr. Ambedkar Law University", "Chennai"),
    ("Law", "School of Excellence in Law", "Chennai"),

    ("Arts and Science", "Loyola College", "Chennai"),
    ("Arts and Science", "Madras Christian College", "Chennai"),
    ("Arts and Science", "Stella Maris College", "Chennai"),
    ("Arts and Science", "Ethiraj College", "Chennai"),

    ("Commerce / Management", "Loyola College", "Chennai"),
    ("Commerce / Management", "Madras Christian College", "Chennai"),
    ("Commerce / Management", "SRM Institute of Science and Technology", "Chennai")
]

cursor.executemany("""
INSERT INTO colleges (category, college_name, location)
VALUES (?, ?, ?)
""", colleges_data)

conn.commit()
conn.close()

print("Datasets created successfully!")
print("streams.db, careers.db, colleges.db created inside datasets folder.")