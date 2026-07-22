# Lab 3: Selection
# Objective: Master the techniques for accessing data using 
# column names, integer positions (iloc), and labels (loc).
 
import pandas as pd

# Creating sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'City': ['New York', 'Paris', 'London', 'Berlin']
}
df = pd.DataFrame(data, index=['a', 'b', 'c', 'd'])

# 1. Selecting Columns
print("--- Select Single Column ---")
print(df['Name'])

# 2. Selecting Rows using .loc[label] (label-based)
print("\n--- Select Row by Label 'b' ---")
print(df.loc['b'])

# 3. Selecting Rows using .iloc[index] (integer position-based)
print("\n--- Select Row at Position 1 (Second Row) ---")
print(df.iloc[1])

# 4. Slicing (Rows and Columns)
print("\n--- Slice Rows 0 to 2, Columns 'Name' and 'Age' ---")
print(df.loc['a':'c', ['Name', 'Age']])


# 5. Conditional Selection (The foundation of filtering)
print("\n--- People older than 30 ---")
print(df[df['Age'] > 30])





# Key Teaching Points for Students:
# •	[] vs .loc vs .iloc:
#     [] is the shorthand for selecting columns.
#    .loc is for label-based indexing (what you see in the index column).
#    .iloc is for integer-positional indexing (0 to n-1, like standard Python lists).
# •	Slicing behavior: 
#           Remind students that .loc is inclusive of the end label, 
#       whereas .iloc (like standard Python slicing) is exclusive of the end index.
# •	Boolean Masks: 
#           Introduce the idea that df['Age'] > 30 creates a series of
#       True/False values that Pandas uses to "mask" or filter the DataFrame.
