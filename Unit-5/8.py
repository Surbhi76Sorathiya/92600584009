
import matplotlib.pyplot as plt

# Data
students = ['Amit', 'Riya', 'Rahul', 'Neha']
marks = [85, 90, 75, 95]

# 1. Line Chart
plt.figure()
plt.plot(students, marks, marker='o')
plt.title("Line Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# 2. Bar Chart
plt.figure()
plt.bar(students, marks)
plt.title("Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# 3. Histogram
plt.figure()
plt.hist(marks, bins=5)
plt.title("Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# 4. Pie Chart
plt.figure()
plt.pie(marks, labels=students, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()
