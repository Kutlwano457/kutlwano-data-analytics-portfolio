STUDENT MENTAL HEALTH ANALYSIS

Portfolio project using Python, Pandas and Matplotlib

Dataset: Fictional student data for educational purposes

import pandas as pd
import matplotlib.pyplot as plt

--------------------------------------------------

1. LOAD THE DATASET

--------------------------------------------------

df = pd.read_csv("student_mental_health.csv")

print("FIRST FIVE ROWS")
print(df.head())

--------------------------------------------------

2. EXPLORE THE DATASET

--------------------------------------------------

print("\nDATASET INFORMATION")
df.info()

print("\nDATASET SHAPE")
print(df.shape)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nSUMMARY STATISTICS")
print(df.describe(include="all"))

--------------------------------------------------

3. KEY PERFORMANCE INDICATORS (KPIs)

--------------------------------------------------

print("\nKEY PERFORMANCE INDICATORS")
print("--------------------------")

print("Total Students:", len(df))
print("Average Age:", round(df["Age"].mean(), 2))
print("Average Study Hours:", round(df["Study_Hours"].mean(), 2))
print("Average Sleep Hours:", round(df["Sleep_Hours"].mean(), 2))

high_stress = (df["Stress_Level"] == "High").sum()
high_anxiety = (df["Anxiety_Level"] == "High").sum()

print("High Stress:", high_stress)
print("High Anxiety:", high_anxiety)

print("High Stress Percentage:", round((high_stress / len(df)) * 100, 1), "%")
print("High Anxiety Percentage:", round((high_anxiety / len(df)) * 100, 1), "%")

--------------------------------------------------

4. STRESS AND ANXIETY DISTRIBUTION

--------------------------------------------------

print("\nSTRESS LEVEL DISTRIBUTION")
print(df["Stress_Level"].value_counts())

print("\nANXIETY LEVEL DISTRIBUTION")
print(df["Anxiety_Level"].value_counts())

--------------------------------------------------

5. COMPARE STUDY AND SLEEP HOURS BY STRESS

--------------------------------------------------

print("\nAVERAGE STUDY HOURS BY STRESS LEVEL")
print(df.groupby("Stress_Level")["Study_Hours"].mean())

print("\nAVERAGE SLEEP HOURS BY STRESS LEVEL")
print(df.groupby("Stress_Level")["Sleep_Hours"].mean())

print("\nSTRESS AND ANXIETY COMPARISON")
print(pd.crosstab(df["Stress_Level"], df["Anxiety_Level"]))

--------------------------------------------------

6. DATA VISUALISATIONS

--------------------------------------------------

Chart 1: Stress level distribution

df["Stress_Level"].value_counts().plot(kind="bar")

plt.title("Student Stress Level Distribution")
plt.xlabel("Stress Level")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()

Chart 2: Average study hours by stress level

df.groupby("Stress_Level")["Study_Hours"].mean().plot(kind="bar")

plt.title("Average Study Hours by Stress Level")
plt.xlabel("Stress Level")
plt.ylabel("Average Study Hours")
plt.tight_layout()
plt.show()

Chart 3: Average sleep hours by stress level

df.groupby("Stress_Level")["Sleep_Hours"].mean().plot(kind="bar")

plt.title("Average Sleep Hours by Stress Level")
plt.xlabel("Stress Level")
plt.ylabel("Average Sleep Hours")
plt.tight_layout()
plt.show()

--------------------------------------------------

END OF ANALYSIS

--------------------------------------------------

print("\nAnalysis completed successfully!")
