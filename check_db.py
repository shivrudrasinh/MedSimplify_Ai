import sqlite3

conn = sqlite3.connect("database/users.db")
cursor = conn.cursor()

print("=== USERS ===")
cursor.execute("SELECT * FROM users")
for row in cursor.fetchall():
    print(row)

print("\n=== REPORTS ===")
cursor.execute("SELECT * FROM reports")
for row in cursor.fetchall():
    print(row)

conn.close()