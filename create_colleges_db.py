import sqlite3

conn = sqlite3.connect("datasets12/colleges.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS colleges (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    degree TEXT,
    college_name TEXT,
    location TEXT,
    min_cutoff REAL,
    max_cutoff REAL,
    min_percentage REAL,
    max_percentage REAL
)
""")
cursor.execute("DELETE FROM colleges")

college_data = [
    # CSE
    ("BE Computer Science", "Anna University CEG", "Chennai", 198, 200, None, None),
    ("BE Computer Science", "MIT Campus", "Chennai", 195, 200, None, None),
    ("BE Computer Science", "SSN College of Engineering", "Chennai", 193, 200, None, None),
    ("BE Computer Science", "Rajalakshmi Engineering College", "Chennai", 185, 200, None, None),

    ("BE Information Technology", "MIT Campus", "Chennai", 193, 200, None, None),
    ("BE Information Technology", "SSN College of Engineering", "Chennai", 190, 200, None, None),
    ("BE Information Technology", "Rajalakshmi Engineering College", "Chennai", 180, 200, None, None),

    ("B.Tech Artificial Intelligence & Data Science", "Rajalakshmi Engineering College", "Chennai", 180, 200, None, None),
    ("B.Tech Artificial Intelligence & Data Science", "SRM IST", "Chennai", 160, 200, None, None),

    ("B.Tech Artificial Intelligence & Machine Learning", "Rajalakshmi Engineering College", "Chennai", 175, 200, None, None),
    ("B.Tech Cyber Security", "SRM IST", "Chennai", 150, 200, None, None),
    ("BE Electronics and Communication", "Panimalar Engineering College", "Chennai", 170, 179.99, None, None),
    ("BE Electrical and Electronics", "Vel Tech High Tech Engineering College", "Chennai", 160, 169.99, None, None),
    ("B.Tech Cyber Security", "Sathyabama Institute of Science and Technology", "Chennai", 150, 159.99, None, None),
    ("B.Tech Information Security", "Hindustan Institute of Technology and Science", "Chennai", 140, 149.99, None, None),

    # BIO
    ("MBBS", "Madras Medical College", "Chennai", 198, 200, None, None),
    ("MBBS", "Stanley Medical College", "Chennai", 197, 200, None, None),
    ("MBBS", "CMC Vellore", "Vellore", 198, 200, None, None),

    ("BDS", "Saveetha Dental College", "Chennai", 194, 200, None, None),
    ("BDS", "SRM Dental College", "Chennai", 192, 200, None, None),

    ("BAMS", "Sri Sairam Ayurveda College", "Chennai", 188, 200, None, None),
    ("BHMS", "Vinayaka Mission Homeopathy College", "Salem", 185, 200, None, None),
    ("BPT", "Sri Ramachandra University", "Chennai", 180, 200, None, None),
    ("B.Sc Nursing", "Apollo College of Nursing", "Chennai", 175, 200, None, None),
    ("B.Pharm", "JSS College of Pharmacy", "Ooty", 170, 200, None, None),
    ("BPT", "Meenakshi Academy of Higher Education", "Chennai", 160, 169.99, None, None),
    ("B.Sc Nursing", "Chettinad College of Nursing", "Chennai", 150, 159.99, None, None),
    ("B.Pharm", "SRM College of Pharmacy", "Chennai", 140, 149.99, None, None),
    ("Biotechnology", "VIT Chennai", "Chennai", 135, 200, None, None),
    # COMMERCE
    ("B.Com", "Loyola College", "Chennai", None, None, 90, 100),
    ("B.Com", "Madras Christian College", "Chennai", None, None, 88, 100),
    ("B.Com", "DG Vaishnav College", "Chennai", None, None, 82, 100),

    ("B.Com CA", "SRM University", "Chennai", None, None, 85, 100),
    ("BBA", "Stella Maris College", "Chennai", None, None, 80, 100),
    ("BCA", "VIT Chennai", "Chennai", None, None, 80, 100),
    ("CA", "ICAI", "India", None, None, 95, 100),
    ("CS", "ICSI", "India", None, None, 90, 100),
    ("CMA", "ICMAI", "India", None, None, 88, 100),
    ("B.Com", "Alpha Arts and Science College", "Chennai", None, None, 70, 79.99),
    ("B.Com", "Guru Nanak College", "Chennai", None, None, 50, 69.99),
    ("B.Com CA", "Prince Shri Venkateshwara Arts and Science College", "Chennai", None, None, 50, 64.99),
    ("BBA", "Hindustan College of Arts and Science", "Chennai", None, None, 60, 79.99),
    ("BCA", "Sathyabama Institute of Science and Technology", "Chennai", None, None, 50, 79.99),

    # BUSINESS MATHS
    ("B.Sc Mathematics", "Loyola College", "Chennai", None, None, 85, 100),
    ("B.Sc Statistics", "Presidency College", "Chennai", None, None, 82, 100),
    ("Actuarial Science", "Madras Christian College", "Chennai", None, None, 90, 100),
    ("Economics", "Loyola College", "Chennai", None, None, 80, 100),
    ("Data Science", "VIT Chennai", "Chennai", None, None, 90, 100),
    ("B.Sc Mathematics", "Guru Nanak College", "Chennai", None, None, 60, 79.99),
    ("B.Sc Statistics", "DG Vaishnav College", "Chennai", None, None, 70, 81.99),
    ("Economics", "Ethiraj College for Women", "Chennai", None, None, 55, 79.99),
    ("Data Science", "Rajalakshmi Engineering College", "Chennai", None, None, 80, 89.99),
    ("B.Com", "Madras Christian College", "Chennai", None, None, 50, 84.99),
]

cursor.executemany("""
INSERT INTO colleges
(degree, college_name, location, min_cutoff, max_cutoff, min_percentage, max_percentage)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", college_data)

conn.commit()
conn.close()

print("colleges.db created successfully!")