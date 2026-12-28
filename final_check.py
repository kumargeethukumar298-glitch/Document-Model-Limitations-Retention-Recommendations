import os

folders = [
    "data/raw",
    "data/processed",
    "models",
    "outputs",
    "outputs/plots",
    "validation",
    "reports"
]

print("FINAL PROJECT CHECK")
print("----------------------")

for folder in folders:
    if os.path.exists(folder):
        print(folder, "- Available")
    else:
        print(folder, "- Missing")

print("\nProject folder check completed!")