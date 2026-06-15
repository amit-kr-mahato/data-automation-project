import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------
# 1. Load Data (SAFE VERSION)
# -----------------------------
file_path = "raw_data.csv"

try:
    df = pd.read_csv(file_path)
    print("Data Loaded Successfully!\n")
except Exception as e:
    print("Error loading file:", e)
    exit()

print("Original Data:")
print(df)

# -----------------------------
# 2. Check Required Columns
# -----------------------------
required_cols = ["Name", "Region", "Sales", "Date"]

for col in required_cols:
    if col not in df.columns:
        print(f"Missing column: {col}")
        exit()

# -----------------------------
# 3. Data Cleaning
# -----------------------------

# Remove duplicates
df = df.drop_duplicates()

# Convert Sales to numeric and handle missing values
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

# Clean text fields
df["Name"] = df["Name"].astype(str).str.strip().str.title()
df["Region"] = df["Region"].astype(str).str.strip().str.title()

# Convert date safely
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

print("\nCleaned Data:")
print(df)

# -----------------------------
# 4. Create Output Folder
# -----------------------------
os.makedirs("output", exist_ok=True)

# -----------------------------
# 5. Save Cleaned Data
# -----------------------------
cleaned_file = "output/cleaned_data.xlsx"
df.to_excel(cleaned_file, index=False)

# -----------------------------
# 6. Summary Report
# -----------------------------
summary = df.groupby("Region")["Sales"].sum().reset_index()

summary_file = "output/summary_report.xlsx"
summary.to_excel(summary_file, index=False)

print("\nSummary Report:")
print(summary)

# -----------------------------
# 7. Visualization (SAFE PLOT)
# -----------------------------
plt.figure(figsize=(6, 4))

plt.bar(summary["Region"], summary["Sales"])

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.tight_layout()

chart_path = "output/sales_chart.png"
plt.savefig(chart_path)
plt.close()

# -----------------------------
# 8. Done
# -----------------------------
print("\nAutomation Completed Successfully!")
print("Files saved in /output folder:")
print("- cleaned_data.xlsx")
print("- summary_report.xlsx")
print("- sales_chart.png")