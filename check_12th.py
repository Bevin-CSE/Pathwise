import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

print("===== CSE DATA =====")
cursor.execute("SELECT * FROM twelfth_cse")
print(cursor.fetchall())

print("\n===== BIO DATA =====")
cursor.execute("SELECT * FROM twelfth_bio")
print(cursor.fetchall())

print("\n===== COMMERCE DATA =====")
cursor.execute("SELECT * FROM twelfth_commerce")
print(cursor.fetchall())

print("\n===== BUSINESS MATHS DATA =====")
cursor.execute("SELECT * FROM twelfth_bm")
print(cursor.fetchall())

conn.close()