import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

cur.execute("select * from students order by marks desc")

for row in cur.fetchall():
    print(row)

con.close()