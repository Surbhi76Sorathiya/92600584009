
import pandas as pd

# Create sample data
data = {
    'Name': ['Amit', 'Riya', 'Rahul'],
    'Marks': [85, 90, 75]
}

df = pd.DataFrame(data)

# Save data into CSV file
df.to_csv("students.csv", index=False)

# Read CSV file
csv_data = pd.read_csv("students.csv")

print("Data from CSV File:")
print(csv_data)

# Save data into Excel file
df.to_excel("students.xlsx", index=False)

# Read Excel file
excel_data = pd.read_excel("students.xlsx")

print("\nData from Excel File:")
print(excel_data)
