# Lab 4: Data Cleaning
# Objective: Learn to identify and remediate common data quality 
# issues using Pandas built-in cleaning methods.

import pandas as pd
import numpy as np

# Creating a messy dataset
data = {
    'Name': ['Alice', 'Bob', np.nan, 'Alice', 'Eva'],
    'Age': [25, np.nan, 35, 25, 22],
    'City': ['New York', 'Paris', 'London', 'New York', None]
}
df = pd.DataFrame(data)
print(df)


# 1. Identifying missing values
print("--- Check for missing values ---")
print(df.isnull().sum()) # Returns count of NaN per column

# 2. Removing duplicates
print("\n--- Removing duplicates ---")
df_cleaned = df.drop_duplicates()
print(df_cleaned)

# 3. Filling missing values (Imputation)
# Fill Age with the mean, fill City with 'Unknown'
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['City'] = df['City'].fillna('Unknown')
print("\n--- Data after filling missing values ---")
print(df)

# 4. Dropping missing values
# Remove any row that still has at least one NaN
df_final = df.dropna()
print("\n--- Data after dropping remaining rows with NaN ---")
print(df_final)









# Key Teaching Points for Students:
# •	The "Dirty" Reality: 
# 
# Real-world data is rarely clean. Students must learn to check for NaN (Not a Number) early in the project.
# •	Imputation Strategy: 
# Teach them that fillna() isn't just about deleting data; 
# it's about making choices. Filling with the mean or median can preserve data size, 
# while dropna() might be necessary if the missing data is too significant.
# •	Duplicates: drop_duplicates() is essential for datasets
# collected from web scraping or multiple merged sources where row redundancy is common.
# •	Data Types: Briefly mention that df.info()
# should be checked again after cleaning to ensure data types 
# (e.g., Float vs. Int) didn't change unexpectedly during cleaning.
