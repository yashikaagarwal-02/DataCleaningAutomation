import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("titanic.csv")

print("Original Dataset")
print(df.head())

# Count duplicates
duplicates = df.duplicated().sum()
print("\nDuplicate Rows:", duplicates)

# Remove duplicates
df = df.drop_duplicates()

# Fill Missing Values
for col in df.columns:
    if pd.api.types.is_numeric_dtype(df[col]):
        df[col] = df[col].fillna(df[col].mean())
    else:
        if not df[col].mode().empty:
            df[col] = df[col].fillna(df[col].mode()[0])

# Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

# Create Report
with open("summary_report.txt", "w") as f:
    f.write("DATA CLEANING REPORT\n")
    f.write("=====================\n\n")
    f.write(f"Original Rows : {len(pd.read_csv('titanic.csv'))}\n")
    f.write(f"Rows After Cleaning : {len(df)}\n")
    f.write(f"Duplicates Removed : {duplicates}\n\n")
    f.write("Missing Values After Cleaning:\n")
    f.write(str(df.isnull().sum()))

# Missing Values Graph
missing = pd.read_csv("titanic.csv").isnull().sum()

plt.figure(figsize=(8,5))
missing.plot(kind="bar")
plt.title("Missing Values")
plt.xlabel("Columns")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("missing_values.png")
plt.close()

# Duplicate Graph
plt.figure(figsize=(4,4))
plt.bar(["Duplicates"], [duplicates])
plt.title("Duplicate Records")
plt.tight_layout()
plt.savefig("duplicate_count.png")
plt.close()

print("\nProject Completed Successfully!")
print("Files Generated:")
print("- cleaned_data.csv")
print("- summary_report.txt")
print("- missing_values.png")
print("- duplicate_count.png")