
import pandas as pd

# Create DataFrame
data = {
    'Name': ['Amit', 'Riya', 'Rahul', 'Neha'],
    'Age': [20, 21, 22, 20],
    'Marks': [85, 90, 75, 95]
}

df = pd.DataFrame(data)

# Display DataFrame
print("Student Data:")
print(df)

# Basic analysis
print("\nMean Marks:")
print(df['Marks'].mean())

print("\nMaximum Marks:")
print(df['Marks'].max())

print("\nMinimum Marks:")
print(df['Marks'].min())

print("\nStatistical Information:")
print(df.describe())
