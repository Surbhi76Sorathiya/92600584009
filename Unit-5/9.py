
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

# Insert records
cur.execute("DELETE FROM Student")

cur.execute("INSERT INTO Student VALUES(1, 'Amit', 85)")
cur.execute("INSERT INTO Student VALUES(2, 'Riya', 90)")
cur.execute("INSERT INTO Student VALUES(3, 'Rahul', 75)")

# Execute SELECT query
cur.execute("SELECT * FROM Student")

# Display records
records = cur.fetchall()

print("Student Records:")
for row in records:
    print(row)

# Save changes
con.commit()

# Close connection
con.close()
