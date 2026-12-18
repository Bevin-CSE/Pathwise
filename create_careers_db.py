import sqlite3

conn = sqlite3.connect("datasets12/careers.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS careers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    degree TEXT,
    career_options TEXT
)
""")

career_data = [

    # ==========================
    # CSE
    # ==========================

    ("BE Computer Science",
     "Software Engineer, Full Stack Developer, Web Developer, App Developer, Cloud Engineer"),

    ("BE Information Technology",
     "IT Engineer, System Analyst, Network Engineer, Software Tester, Cloud Engineer"),

    ("B.Tech Artificial Intelligence & Data Science",
     "AI Engineer, Data Scientist, Machine Learning Engineer, Data Analyst"),

    ("B.Tech Artificial Intelligence & Machine Learning",
     "Machine Learning Engineer, AI Developer, NLP Engineer, Computer Vision Engineer"),

    ("BE Electronics and Communication",
     "Embedded Engineer, Telecom Engineer, IoT Engineer, VLSI Engineer"),

    ("BE Electrical and Electronics",
     "Electrical Engineer, Power Systems Engineer, Automation Engineer"),

    ("B.Tech Cyber Security",
     "Cyber Security Analyst, Ethical Hacker, Security Engineer, Penetration Tester"),

    ("B.Tech Information Security",
     "Information Security Analyst, SOC Analyst, Security Consultant"),


    # ==========================
    # BIO
    # ==========================

    ("MBBS",
     "Doctor, Physician, Surgeon, Medical Officer"),

    ("BDS",
     "Dentist, Dental Surgeon"),

    ("BAMS",
     "Ayurvedic Doctor, Medical Practitioner"),

    ("BHMS",
     "Homeopathy Doctor"),

    ("BPT",
     "Physiotherapist, Rehabilitation Specialist"),

    ("B.Sc Nursing",
     "Staff Nurse, Nursing Officer, ICU Nurse"),

    ("B.Pharm",
     "Pharmacist, Drug Inspector, Medical Representative"),

    ("Biotechnology",
     "Biotechnology Scientist, Research Associate, Lab Scientist"),


    # ==========================
    # COMMERCE
    # ==========================

    ("B.Com",
     "Accountant, Auditor, Tax Consultant, Financial Analyst"),

    ("B.Com CA",
     "Accountant, ERP Consultant, Software Accountant"),

    ("BBA",
     "Business Analyst, HR Manager, Marketing Executive"),

    ("BCA",
     "Software Developer, Web Developer, Database Administrator"),

    ("CA",
     "Chartered Accountant, Financial Consultant, Auditor"),

    ("CS",
     "Company Secretary, Corporate Legal Advisor"),

    ("CMA",
     "Cost Accountant, Finance Manager"),


    # ==========================
    # BUSINESS MATHS
    # ==========================

    ("B.Sc Mathematics",
     "Mathematician, Data Analyst, Lecturer"),

    ("B.Sc Statistics",
     "Statistician, Data Analyst, Research Analyst"),

    ("Actuarial Science",
     "Actuary, Risk Analyst, Investment Analyst"),

    ("Economics",
     "Economist, Economic Analyst, Policy Analyst"),

    ("Data Science",
     "Data Scientist, AI Engineer, Machine Learning Engineer")

]

cursor.executemany("""
INSERT INTO careers (degree, career_options)
VALUES (?, ?)
""", career_data)

conn.commit()
conn.close()

print("careers.db created successfully!")