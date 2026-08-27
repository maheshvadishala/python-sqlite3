import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

students = [
    (1,"Mahesh", 18, "python", 90),
    (2, "Prasad", 20,"ava", 72),
    (3, "Nagu", 21,"python", 90),
    (4, "Leela", 20, "SQL", 68),
    (5,"bhuvana",19, "java", 83),
]
cur.executemany("INSERT INTO students VALUES (?,?,?,?,?)", students)
con.commit()

print("data inserted successfully")
con.close()