import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

cur.execute("select name from students")
for row in cur.fetchall():
    print(row[0])

con.close()