import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd

students = pd.DataFrame({
    "Name": ["Khushi", "Riya", "Priya"]
}, index=[1, 2, 3])

marks = pd.DataFrame({
    "Marks": [85, 90, 78]
}, index=[1, 2, 3])

result = students.join(marks)

print(result)