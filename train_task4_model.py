import pandas as pd
import os

file_path = "data/raw/practice-data (2).csv"

data = pd.read_csv(file_path)

print("DATA LOADED SUCCESSFULLY")
print(data.head())

print("\nDataset Information:")
print(data.info())

print("\nMissing Values:")
print(data.isnull().sum())

print("\nChurn Count:")
print(data["churn"].value_counts())

print("\nData Summary:")
print(data.describe())

print("\nTask 4 Data Loading Completed!")