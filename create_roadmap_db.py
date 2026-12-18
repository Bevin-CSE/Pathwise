import sqlite3

conn = sqlite3.connect("datasets12/roadmap.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS roadmap (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    degree TEXT,
    roadmap_steps TEXT
)
""")

roadmap_data = [
    # CSE
    ("BE Computer Science", "Learn C → Python → Data Structures → DBMS → Web Development → Internship → Placement"),
    ("BE Information Technology", "Networking → DBMS → Cloud Computing → Web Development → Internship → IT Job"),
    ("B.Tech Artificial Intelligence & Data Science", "Python → Statistics → Machine Learning → Data Visualization → AI Projects → Internship"),
    ("B.Tech Artificial Intelligence & Machine Learning", "Python → Linear Algebra → ML Algorithms → Deep Learning → AI Projects → Internship"),
    ("BE Electronics and Communication", "Electronics Basics → Signals → Embedded Systems → IoT → Hardware Projects → Internship"),
    ("BE Electrical and Electronics", "Circuit Theory → Electrical Machines → Power Systems → Automation → Core Internship"),
    ("B.Tech Cyber Security", "Networking → Linux → Ethical Hacking → Web Security → CTF Practice → Security Internship"),
    ("B.Tech Information Security", "Cyber Law Basics → Network Security → Security Tools → SOC Practice → Internship"),

    # BIO
    ("MBBS", "NEET Preparation → MBBS Admission → Clinical Subjects → Internship → PG MD/MS → Doctor"),
    ("BDS", "NEET Preparation → BDS Admission → Dental Practice → Internship → Dentist"),
    ("BAMS", "NEET Preparation → Ayurveda Studies → Clinical Internship → Ayurvedic Doctor"),
    ("BHMS", "NEET Preparation → Homeopathy Studies → Internship → Homeopathy Doctor"),
    ("BPT", "Physiotherapy Basics → Anatomy → Clinical Practice → Internship → Physiotherapist"),
    ("B.Sc Nursing", "Nursing Foundation → Hospital Training → Clinical Internship → Registered Nurse"),
    ("B.Pharm", "Pharmacy Basics → Pharmacology → Industrial Training → Pharmacist"),
    ("Biotechnology", "Biology Basics → Lab Skills → Research Methods → Internship → Biotech Research"),

    # COMMERCE
    ("B.Com", "Accounting Basics → Tally → GST → Taxation → Internship → Accountant"),
    ("B.Com CA", "Accounting → Computer Applications → ERP Tools → Internship → Software Accountant"),
    ("BBA", "Management Basics → Marketing → HR → Internship → MBA Optional → Manager"),
    ("BCA", "Programming Basics → Python → Web Development → Projects → Internship → Software Developer"),
    ("CA", "CA Foundation → CA Intermediate → Articleship → CA Final → Chartered Accountant"),
    ("CS", "CSEET → Executive Programme → Professional Programme → Training → Company Secretary"),
    ("CMA", "CMA Foundation → Intermediate → Practical Training → Final → Cost Accountant"),

    # BM
    ("B.Sc Mathematics", "Higher Mathematics → Statistics → Programming Basics → Data Analysis → Higher Studies"),
    ("B.Sc Statistics", "Statistics Basics → Probability → Data Analytics → Tools → Statistician"),
    ("Actuarial Science", "Maths Foundation → Actuarial Exams → Risk Analysis → Internship → Actuary"),
    ("Economics", "Microeconomics → Macroeconomics → Data Analysis → Research → Economist"),
    ("Data Science", "Python → Statistics → Machine Learning → Projects → Internship → Data Scientist")
]

cursor.executemany("""
INSERT INTO roadmap (degree, roadmap_steps)
VALUES (?, ?)
""", roadmap_data)

conn.commit()
conn.close()

print("roadmap.db created successfully!")