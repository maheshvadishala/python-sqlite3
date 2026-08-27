import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

cur.execute("select count(*) from students")


res = cur.fetchone()
print("Total students:", res[0])

con.close()