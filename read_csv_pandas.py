import pandas as pd

df = pd.read_csv("students.csv")

# Display the entire data
print(" Full DataFrame:")
print(df)

# Show first few rows 
print("\n Head (first 5 rows):")
print(df.head(2))

# Show last few rows
print("\n Tail (last 5 rows):")
print(df.tail(3))

# Describe numerical data (mean, std, min, max,etc)
print("\n Describe statistics:")
print(df.describe())

# Display info about DataFrame
print("\nℹ DataFrame Info:")
print(df.info())

# Get column names
print("\n Column Names:")
print(df.columns)

# Get number of rows and columns
print("\n Shape of DataFrame (rows, columns):")
print(df.shape)
