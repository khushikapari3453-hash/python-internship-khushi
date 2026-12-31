import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd

data = {
    "Date": [
        "2026-01-10",
        "2026-02-15",
        "2026-03-20",
        "2026-04-25"
    ],
    "Revenue": [5000, 7000, 6000, 8000]
}

df = pd.DataFrame(data)

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Extract date details
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
df["Week"] = df["Date"].dt.isocalendar().week
df["Day_Name"] = df["Date"].dt.day_name()

print(df)