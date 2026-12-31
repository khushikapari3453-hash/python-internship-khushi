import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd

data = {
    "City": ["Rajkot", "Rajkot", "Surat", "Surat", "Ahmedabad"],
    "Product": ["Shoes", "Bags", "Shoes", "Bags", "Shoes"],
    "Revenue": [5000, 3000, 4000, 2000, 6000]
}

df = pd.DataFrame(data)

result = pd.pivot_table(
    df,
    values="Revenue",
    index="City",
    columns="Product",
    aggfunc="sum",
    fill_value=0
)

print(result)