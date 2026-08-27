import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

students = [
    (106, "Arjun", 18, "Python", 82),
    (107, "Anil", 19, "Java", 75),
    (108, "Asha", 18, "Python", 91),
    (109, "Bharath", 20, "SQL", 67),
    (110, "Charan", 19, "Java", 88),
    (111, "Deepak", 18, "Python", 73),
    (112, "Ajay", 19, "SQL", 80),
    (113, "Kiran", 20, "Java", 69),
    (114, "Amar", 18, "Python", 95),
    (115, "Ravi", 19, "SQL", 84)
]

cur.executemany(
    "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
    students
)

con.commit()

print("10 students inserted successfully")

con.close()