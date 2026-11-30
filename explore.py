
import pandas as pd
import json
import glob

file = sorted(glob.glob("data/raw/jobs_*.json"))[-1]

with open(file, encoding="utf-8") as f:
    data = json.load(f)

df = pd.json_normalize(data)

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values (%):")
print((df.isna().mean() * 100).sort_values(ascending=False).head(10))

print("\nJobs by Search Role:")
print(df["search_role"].value_counts())

print("\nTop 10 Locations:")
print(df["location.display_name"].value_counts().head(10))

print("\nSalary Statistics:")
print(df[["salary_min", "salary_max"]].describe())

print("\nUnique Companies:")
print(df["company.display_name"].nunique())

print("\nMissing Salary Percentage:")
print(df[["salary_min", "salary_max"]].isna().mean() * 100)


print("\nLocation Counts:")
print(df["location.display_name"].value_counts().head(20))
