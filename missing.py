import pandas as pd
import numpy as np


data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Age": [25, np.nan, 30, 22, np.nan],
    "Salary": [50000, 60000, np.nan, 45000, 52000],
    "City": ["Mumbai", "Delhi", None, "Chennai", "Pune"]
}

df = pd.DataFrame(data)

print("Original Dataset:\n", df)


print("\nMissing Values (True = Missing):")
print(df.isnull())

print("\nCount of Missing Values in Each Column:")
print(df.isnull().sum())


drop_rows = df.dropna()
print("\nDataset after Dropping Rows with Missing Values:")
print(drop_rows)

drop_columns = df.dropna(axis=1)
print("\nDataset after Dropping Columns with Missing Values:")
print(drop_columns)


df["Age"].fillna(df["Age"].mean(), inplace=True)        # Mean
df["Salary"].fillna(df["Salary"].median(), inplace=True) # Median
df["City"].fillna(df["City"].mode()[0], inplace=True)    # Mode

print("\nDataset after Mean/Median/Mode Imputation:")
print(df)


df_constant = df.fillna("Unknown")
print("\nDataset after Filling with Constant:")
print(df_constant)

df_ffill = df.fillna(method="ffill")
df_bfill = df.fillna(method="bfill")

print("\nForward Fill:")
print(df_ffill)

print("\nBackward Fill:")
print(df_bfill)


df_interpolate = df.copy()
df_interpolate["Age"] = df_interpolate["Age"].interpolate()
df_interpolate["Salary"] = df_interpolate["Salary"].interpolate()

print("\nDataset after Interpolation:")
print(df_interpolate)


print("\nFinal Missing Values Count:")
print(df.isnull().sum())