import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

cur.execute("SELECT * FROM students WHERE id = 3")

print(cur.fetchone())

con.close()