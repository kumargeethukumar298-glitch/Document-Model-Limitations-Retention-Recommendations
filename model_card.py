import pandas as pd

data = pd.read_csv("data/raw/practice-data (2).csv")

print("CUSTOMER CHURN - MODEL CARD")
print("-----------------------------")

print("Project: Customer Churn Prediction")
print("Model: Decision Tree Classifier")
print("Dataset: Customer Practice Data")
print("Target: Churn")
print("Features: Tenure, Monthly Charge, Tickets, Contract")

print("Purpose: Predict customer churn.")
print("Usage: Identify customers who may leave.")
print("Limitation: Predictions may not always be accurate.")

print("\nModel Card created successfully!")