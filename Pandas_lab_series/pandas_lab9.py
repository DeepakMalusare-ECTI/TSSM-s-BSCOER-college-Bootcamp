# Lab 9: Exporting Data
# Objective: Learn to save your cleaned and analyzed DataFrames into various file formats 
# using Pandas output methods.
 
import pandas as pd

# Creating a sample processed DataFrame
data = {
    'Department': ['IT', 'HR', 'Finance'],
    'Avg_Salary': [75000, 52500, 92500]
}
df = pd.DataFrame(data)

# 1. Exporting to CSV
# 'index=False' is usually recommended to avoid saving the row numbers as a column
df.to_csv('processed_data.csv', index=False)
print("--- Data exported to CSV successfully ---")

# 2. Exporting to Excel
# Requires 'openpyxl' library
df.to_excel('processed_data.xlsx', index=False, sheet_name='Summary')
print("--- Data exported to Excel successfully ---")

# 3. Exporting to JSON
df.to_json('processed_data.json', orient='records', indent=4)
print("--- Data exported to JSON successfully ---")

# Key Teaching Points for Students:
# •	The index=False Parameter: This is the most common "gotcha." By default, Pandas saves the index (0, 1, 2...) as the first column in your file. Most of the time, this is not needed and adds "noise" to the exported data.
# •	Choosing the Format:
# o	CSV: Universal, lightweight, and works in any software (Notepad, Excel, SQL tools).
# o	Excel: Great for non-technical stakeholders who need to review the data.
# o	JSON: The standard for web applications and API data exchange.
# •	Data Integrity: Emphasize that exporting is the "final step" of the pipeline. Always verify that the file was created in the expected directory and that the contents match the DataFrame in memory.
