import sqlite3

conn = sqlite3.connect("college.db")
cur = conn.cursor()
cur.execute("SELECT MAX(marks), MIN(marks) FROM students")

result = cur.fetchone()

print("Highest marks:", result[0])
print("Lowest marks:", result[1])

conn.close()
