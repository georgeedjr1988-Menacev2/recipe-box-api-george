import sqlite3

db_path = "recipes.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("Tables:")
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print(cursor.fetchall())

print("\nUser rows:")
# Adjust column names if needed
cursor.execute("PRAGMA table_info(users);")
print("users columns:", cursor.fetchall())

cursor.execute("SELECT * FROM users;")
for row in cursor.fetchall():
    print(row)

conn.close()