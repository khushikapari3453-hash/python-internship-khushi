import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd

data = {
    "Date": [
        "2026-01-05",
        "2026-01-15",
        "2026-01-25",
        "2026-02-05",
        "2026-02-15",
        "2026-03-05"
    ],
    "Revenue": [1000, 2000, 1500, 3000, 2500, 4000]
}

df = pd.DataFrame(data)

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Set Date as index
df = df.set_index("Date")

print("Original Data:")
print(df)

# Monthly Resampling
monthly_revenue = df["Revenue"].resample("ME").sum()

print("\nMonthly Revenue:")
print(monthly_revenue)

weekly_revenue = df["Revenue"].resample("W").sum()

print("\nWeekly Revenue:")
print(weekly_revenue)