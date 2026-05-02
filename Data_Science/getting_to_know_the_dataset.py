import pandas as pd

"""
- Getting to know the dataset

  Purpose
  1) To understand the general structure of the dataset and examine its basic characteristic
  2) Performing necessary initial checks before data analysis

"""
# Load the dataset
df = pd.read_csv("Data_Science\e_ticaret_veri_seti.csv")

# Examine the first and last rows of the datset
print(df.head())
print(df.tail())

# Check the size and columns of the dataset
# df.shape returns (number of rows, number of columns)
number_of_rows = df.shape[0]
number_of_columns = df.shape[1]
print(number_of_rows)
print(number_of_columns)

for i, column in enumerate(df.columns, start = 1):
  print(f"{i}. {column}")

# Examine the general information of the dataset
print(df.info()) #names of columns, data types, missing value

# View summary statistics
print(df.describe()) # Basic statistics for numerical columns

# Check data types
print(df.dtypes)

# Seperate numerical and categorical columns
numerical_columns = df.select_dtypes(include=["int64", "float64"]).columns
print(numerical_columns)

# Examine the number of unique values
for column in df.columns :
  print(f"{column}: {df[column].nunique()}")