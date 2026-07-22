# Viewing/Inspecting Data
# Objective: Learn how to quickly explore the characteristics 
# of a DataFrame using built-in Pandas methods.

import pandas as pd

# Creating a sample DataFrame for inspection
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank'],
    'Age': [25, 30, 35, 40, 22, 28],
    'Salary': [50000, 60000, 75000, 90000, 45000, 52000],
    'Department': ['HR', 'IT', 'IT', 'Finance', 'HR', 'IT']
}
df = pd.DataFrame(data)

# 1. Preview the data
print("--- First 3 rows ---")
print(df.head(3)) # Default is 5

print("\n--- Last 2 rows ---")
print(df.tail(2))

# 2. Inspecting structure and metadata (data about data/Schema)
print("\n--- Summary Info ---")
df.info() # Shows index, columns, data types, and non-null counts


# 3. Statistical summary
print("\n--- Descriptive Statistics ---")
print(df.describe()) # Provides count, mean, std, min, max, etc. for numeric cols


# 4. Accessing attributes
print("\n--- Columns and Shape ---")
print(f"Columns: {df.columns}")
print(f"Dimensions: {df.shape}") # (rows, columns)







# Key Teaching Points for Students:
# •	df.head()/df.tail():
#     Essential for "sanity checking" that the data loaded correctly.
# •	df.info(): 
#          The most important command for spotting missing values (look at non-null counts) 
#           and incorrect data types (e.g., numbers stored as strings).
# •	df.describe(): 
#       A quick way to find outliers (look at the distance between min and max or 
#       compare the mean to the median/50%).
# •	df.shape: 
#       Always useful to verify you haven't accidentally 
#       dropped or duplicated rows during processing.
