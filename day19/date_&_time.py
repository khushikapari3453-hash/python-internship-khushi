import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd

data = {
    "Date": ["2026-01-10", "2026-02-15", "2026-03-20"],
    "Revenue": [5000, 7000, 6000]
}

df = pd.DataFrame(data)

print("Before Conversion:")
print(df.dtypes)

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

print("\nAfter Conversion:")
print(df.dtypes)

print("\nData:")
print(df)