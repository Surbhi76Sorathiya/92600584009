
import sqlite3

# Connect to database
con = sqlite3.connect("student.db")

# Create cursor
cur = con.cursor()

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS Student(
    RollNo INTEGER,
    Name TEXT,
    Marks INTEGER
)
""")

# Insert sample records
cur.execute("DELETE FROM Student")

data = [
    (1, 'Amit', 85),
    (2, 'Riya', 90),
    (3, 'Rahul', 75),
    (4, 'Neha', 95),
    (5, 'Karan', 80)
]

cur.executemany("INSERT INTO Student VALUES(?,?,?)", data)
con.commit()

# 1. fetchone()
cur.execute("SELECT * FROM Student")
print("Using fetchone():")
print(cur.fetchone())

# 2. fetchmany()
cur.execute("SELECT * FROM Student")
print("\nUsing fetchmany():")
print(cur.fetchmany(3))

# 3. fetchall()
cur.execute("SELECT * FROM Student")
print("\nUsing fetchall():")
print(cur.fetchall())

# Close connection
con.close()
