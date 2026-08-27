import sqlite3

conn = sqlite3.connect('college.db')
cur = conn.cursor()

cur.execute("select avg(marks) from students")
res = cur.fetchall()
print("Average marks of students:", res[0][0])
conn.close()