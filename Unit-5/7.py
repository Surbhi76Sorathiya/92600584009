
import pandas as pd

# Create DataFrame with missing values
data = {
    'Name': ['Amit', 'Riya', 'Rahul', 'Neha'],
    'Marks': [85, None, 75, None]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Remove missing values
print("\nAfter dropna():")
print(df.dropna())

# Replace missing values with 0
print("\nAfter fillna():")
print(df.fillna(0))
