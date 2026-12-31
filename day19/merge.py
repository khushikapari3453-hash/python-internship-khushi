import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd

students = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Khushi", "Riya", "Priya"]
})

marks = pd.DataFrame({
    "ID": [1, 2, 3],
    "Marks": [85, 90, 78]
})

result = pd.merge(students, marks, on="ID")

print(result)