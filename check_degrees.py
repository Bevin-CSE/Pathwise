import sqlite3

conn = sqlite3.connect("datasets12/degrees.db")
cursor = conn.cursor()

cursor.execute("""
SELECT stream,
       degree,
       min_cutoff,
       max_cutoff,
       min_percentage,
       max_percentage
FROM degrees
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()