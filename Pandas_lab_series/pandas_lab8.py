# Lab 8: Importing Data
# Objective: Learn to load various file formats into a Pandas DataFrame and manage 
# common import configurations.
 
import pandas as pd

# 1. Importing from CSV (The most common format)
# Use 'index_col' to specify which column should be the row label
# Use 'sep' if the file is delimited by tabs or semicolons
# df_csv = pd.read_csv('data.csv', index_col='ID')

# 2. Importing from Excel
# Requires 'openpyxl' library installed (pip install openpyxl)
# df_excel = pd.read_excel('data.xlsx', sheet_name='Sheet1')

# 3. Importing from JSON
# Useful for web data and API responses
# df_json = pd.read_json('data.json')

# --- Demonstrating a common workflow with a sample URL ---
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

print("--- Data Imported Successfully ---")
print(f"Shape of imported data: {df.shape}")
print(df.head())


# Key Teaching Points for Students:
# •	The "Working Directory" Trap: Students often struggle because Python cannot find their file. Teach them to use import os and os.getcwd() to check where Python is looking for files.
# •	Format Flexibility: Emphasize that Pandas provides a read_ method for almost every major data format.
# •	Performance: Briefly mention that for extremely large datasets (Gigabytes in size), reading the whole file at once might crash the system. Mention chunksize as a parameter to read files in smaller, manageable pieces.
# •	Dependencies: Remind them that reading Excel files (.xlsx) requires the openpyxl engine, which is a common point of confusion for beginners.

