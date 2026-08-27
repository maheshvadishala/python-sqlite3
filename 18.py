import sqlite3
con = sqlite3.connect("college.db")
cur = con.cursor()

cur.execute("""
SELECT course, AVG(marks)
FROM students
GROUP BY course
""")

for row in cur.fetchall():
    print(row)

con.close()