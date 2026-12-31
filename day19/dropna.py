import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd

data = {
    "Name": ["Khushi", "Riya", "Priya"],
    "Marks": [85, None, 78]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

result = df.dropna()

print("\nAfter dropna:")
print(result)