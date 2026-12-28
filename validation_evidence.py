import pandas as pd
import os

data = pd.read_csv("data/raw/practice-data (2).csv")

print("VALIDATION EVIDENCE")
print("-------------------------")

print("Total Records:", len(data))

print("Missing Values:")
print(data.isnull().sum())

print("\nDuplicate Customer IDs:")
print(data["customer_id"].duplicated().sum())

print("\nDataset Columns:")
print(data.columns.tolist())

print("\nValidation completed successfully!")