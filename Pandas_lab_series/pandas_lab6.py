# Lab 6: Join/Combine
# Objective: Understand the difference between concat, 
# merge, and join to combine multiple DataFrames effectively.

import pandas as pd

# DataFrames for combining
df1 = pd.DataFrame({'ID': [1, 2, 3], 'Name': ['Alice', 'Bob', 'Charlie']})
df2 = pd.DataFrame({'ID': [1, 2, 4], 'Salary': [50000, 60000, 70000]})


# 1. Concat (Stacking data vertically or horizontally)
df_concat = pd.concat([df1, df2], axis=1)
print("--- Concat (Side-by-Side) ---")
print(df_concat)

# 2. Merge (Database-style joins)
# 'inner' join keeps only IDs present in both
df_inner = pd.merge(df1, df2, on='ID', how='inner')
print("\n--- Merge (Inner Join on ID) ---")
print(df_inner)

# 'left' join keeps everything from df1, adds matching data from df2
df_left = pd.merge(df1, df2, on='ID', how='left')
print("\n--- Merge (Left Join on ID) ---")
print(df_left)

# for other joins   how=      ''right'  , 'outer'   'cross'




# Key Teaching Points for Students:
# •	concat vs merge:
# o	Use concat when you are simply stacking tables (e.g., adding more rows from a similar source).
# o	Use merge when you need to link tables based on a common "key" (like an ID or Date), similar to SQL joins.
# •	Join Types:
# o	Inner: Only includes rows where the key exists in both tables.
# o	Left: Keeps all rows from the first table and fills with NaN if no match is found in the second.
# •	The "Key" Column: Emphasize that the column used to merge (the on parameter) must exist in both DataFrames for the join to work correctly.
