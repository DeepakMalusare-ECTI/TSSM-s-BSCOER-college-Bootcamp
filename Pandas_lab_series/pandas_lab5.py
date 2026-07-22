# Lab 5: Filter, Sort, and Groupby
# Objective: Learn to slice the data logically, organize it for readability, 
# and perform complex aggregations.

import pandas as pd

# Creating a dataset
data = {
    'Department': ['IT', 'IT', 'HR', 'HR', 'Finance', 'Finance'],
    'Employee': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank'],
    'Salary': [70000, 80000, 50000, 55000, 90000, 95000]
}
df = pd.DataFrame(data)
print(df)

# 1. Filtering Data (Conditional)
# Select rows where Salary > 60000
high_earners = df[df['Salary'] > 60000]
print("--- High Earners (Filter) ---")
print(high_earners)


# 2. Sorting Data
# Sort by Salary in descending order
sorted_df = df.sort_values(by='Salary', ascending=False)
print("\n--- Sorted by Salary (Descending) ---")
print(sorted_df)


# 3. Groupby and Aggregation
# Group by Department and calculate the mean salary
grouped_df = df.groupby('Department')['Salary'].mean()
print("\n--- Average Salary per Department ---")
print(grouped_df)

# 4. Multiple Aggregations
# Group by Department and get min, max, and count of employees
multi_agg = df.groupby('Department')['Salary'].agg(['min', 'max', 'count'])
print("\n--- Detailed Department Stats ---")
print(multi_agg)





# Key Teaching Points for Students:
# •	The "Split-Apply-Combine" Pattern: Explain that groupby follows this logic:
# 1.	Split the data into groups based on some criteria.
# 2.	Apply a function (like mean, sum, or count) to each group independently.
# 3.	Combine the results into a new data structure.
# •	Boolean Filtering: Ensure students understand that df['Salary'] > 60000 is actually a filter they apply to the DataFrame, not a copy of the data.
# •	Chaining: Show them they can chain operations: df.sort_values('Salary').groupby('Department').head(1) (finding the top earner in each department).
