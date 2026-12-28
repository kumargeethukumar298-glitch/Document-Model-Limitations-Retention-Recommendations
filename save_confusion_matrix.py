import pandas as pd

data = pd.read_csv("data/raw/practice-data (2).csv")

print("VALIDATION SUMMARY")
print("----------------------")

print("Total Customers:", len(data))
print("Churn Count:")
print(data["churn"].value_counts())

print("\nMissing Values:")
print(data.isnull().sum())

print("\nConfusion Matrix preparation completed!")