import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("PRAGMA integrity_check;")
print(cursor.fetchone())

conn.close()