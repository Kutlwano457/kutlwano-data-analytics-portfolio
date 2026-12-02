# Student Mental Health Analysis
# Portfolio project using Python and Pandas

import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("student_mental_health.csv")

# Display the first five rows
print("First five rows:")
print(df.head())

# Check dataset information
print("\nDataset information:")
print(df.info())

# Check for missing values
print("\nMissing values:")
print(df.isnull().sum())

# Summary statistics
print("\nSummary statistics:")
print(df.describe(include="all"))

# Check the number of rows and columns
print("\nDataset shape:")
print(df.shape)
