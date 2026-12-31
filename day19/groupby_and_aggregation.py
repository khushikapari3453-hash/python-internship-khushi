import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd

data = {
    "City": ["Rajkot", "Surat", "Rajkot", "Ahmedabad", "Surat"],
    "Revenue": [5000, 3000, 4000, 6000, 2000]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# GroupBy and Sum
print("\nTotal Revenue by City:")
print(df.groupby("City")["Revenue"].sum())

# Mean
print("\nAverage Revenue by City:")
print(df.groupby("City")["Revenue"].mean())

# Count
print("\nCount by City:")
print(df.groupby("City")["Revenue"].count())