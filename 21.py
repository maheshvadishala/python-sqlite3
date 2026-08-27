import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

while True:

    print("\n--- STUDENT CRUD ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        id = int(input("Enter ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        marks = int(input("Enter Marks: "))

        cur.execute(
            "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
            (id, name, age, course, marks)
        )

        con.commit()

        print("Student added")

    elif choice == "2":

        cur.execute("SELECT * FROM students")

        for row in cur.fetchall():
            print(row)

    elif choice == "3":

        id = int(input("Enter ID: "))
        marks = int(input("Enter new marks: "))

        cur.execute(
            "UPDATE students SET marks = ? WHERE id = ?",
            (marks, id)
        )

        con.commit()

        print("Marks updated")

    elif choice == "4":

        id = int(input("Enter ID: "))

        cur.execute(
            "DELETE FROM students WHERE id = ?",
            (id,)
        )

        con.commit()

        print("Student deleted")

    elif choice == "5":

        print("Program ended")
        break

    else:

        print("Invalid choice")

con.close()