import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

cur.execute("""
SELECT * FROM students
WHERE marks BETWEEN 60 AND 90
""")

for row in cur.fetchall():
    print(row)

con.close()