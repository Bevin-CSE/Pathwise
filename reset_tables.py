import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS twelfth_cse")
cursor.execute("DROP TABLE IF EXISTS twelfth_bio")
cursor.execute("DROP TABLE IF EXISTS twelfth_commerce")
cursor.execute("DROP TABLE IF EXISTS twelfth_bm")

conn.commit()
conn.close()

print("Old 12th tables deleted successfully!")