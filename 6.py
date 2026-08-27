import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

cur.execute("select * from students WHERE marks > 75 ")

for row in cur.fetchall():
    print(row)
con.close()