# Lab 1: Creating Test Objects
# Objective: Learn to create primary Pandas data structures (Series and DataFrames) 
# using dictionaries, lists, and NumPy arrays.
 
import pandas as pd
import numpy as np

# 1. Creating a Series
# A Series is a one-dimensional array-like object.
data_list = [10, 20, 30, 40, 50]
s = pd.Series(data_list, name="Numbers")
print("--- Series ---")
print(s)


# 2. Creating a DataFrame from a Dictionary
# A DataFrame is a 2D labeled data structure.
data_dict = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Paris', 'London']
}
df = pd.DataFrame(data_dict)
print("\n--- DataFrame from Dictionary ---")
print(df)



# 3. Creating a DataFrame from NumPy Array
# Useful when working with generated data.
np_array = np.array([[1, 2], [3, 4], [5, 6]])
df_np = pd.DataFrame(np_array, columns=['Col_A', 'Col_B'])
print("\n--- DataFrame from NumPy Array ---")
print(df_np)






# Key Teaching Points for Students:
# •	Series: Think of it as a single column of a table. It always has an index.
# •	DataFrame: Think of it as a spreadsheet or SQL table. 
# 
# It consists of multiple Series that share the same index.
# •	Flexibility: Emphasize that Pandas is highly flexible; 
# 
# it can accept standard Python lists, dictionaries, or the high-performance arrays from the NumPy library.
