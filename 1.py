import sqlite3

conn = sqlite3.connect('college.db')

print("database created successdully")

conn.close()