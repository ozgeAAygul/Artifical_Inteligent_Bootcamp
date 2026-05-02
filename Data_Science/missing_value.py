import pandas as pd

"""
Missing Value
  Purpose
  1) To identify missing data and apply different missing data resolution methods
  2) To save the updated dataset to be used in education
"""

# Load the dataset 
df = pd.read_csv("Data_Science\e_ticaret_veri_seti.csv")

# Identify missing data
print(df.isnull().sum())

# Calculate missing data percentages
missing_values = df.isnull().sum()
missing_rate = 100 * (missing_values / len(df))
print(missing_rate)

# Examine rows containing missing data 
missing_rows = df[df.isnull().any(axis=1)]
print(missing_rows.head(10))

# Delete missing data
df_deleted = df.dropna() # we use dropna to remove rows containing missing values from the dataset
print(df_deleted.shape)

# Fill in numerical missing data with the mean
# Fill in numerical missing data with the median
# Fill in numerical missing data with the mode
# Fill in categorical missing data with the mode
# Fill in categorical missing data with a constant value
# Create the updated dataset to be used in education
# Save the edited dataset