# Lab 7: Statistics
# Objective: Learn to calculate central tendencies, dispersion, 
# and correlations to understand the underlying patterns in your datasets.

import pandas as pd
import numpy as np

# Creating a sample dataset
data = {
    'Category': ['A', 'A', 'B', 'B', 'C', 'C'],
    'Value': [10, 20, 15, 25, 30, 40],
    'Bonus': [1, 2, 1, 3, 2, 4]
}
df = pd.DataFrame(data)

# 1. Descriptive Statistics (General)
print("--- Mean, Median, and Mode ---")
print(f"Mean: {df['Value'].mean()}")
print(f"Median: {df['Value'].median()}")
print(f"Mode:\n{df['Value'].mode()}")

# 2. Dispersion (Variation)
print("\n--- Standard Deviation and Variance ---")
print(f"Std Dev: {df['Value'].std():.2f}")
print(f"Variance: {df['Value'].var():.2f}")

# 3. Correlation (Relationships between variables)
# Helps identify if variables move together
print("\n--- Correlation Matrix ---")
print(df.corr(numeric_only=True))

# 4. Grouped Statistics
# Applying multiple statistical operations at once
stats = df.groupby('Category')['Value'].agg(['sum', 'mean', 'std'])
print("\n--- Grouped Statistics ---")
print(stats)


# Key Teaching Points for Students:
# •	Central Tendency: Explain why we use both mean and median. The mean is sensitive to outliers, whereas the median is robust.
# •	Dispersion: Use standard deviation to explain how "spread out" the data is. A high standard deviation means the data points are far from the average.
# •	Correlation (.corr()): Explain that a value close to 1 indicates a strong positive relationship (as one goes up, the other goes up), while -1 indicates a strong negative relationship. This is a critical skill for predictive modeling later on.
# •	numeric_only=True: Remind students that Pandas 2.0+ requires this argument when calculating statistics on DataFrames that contain non-numeric columns (like strings or dates).
