# Day 13 – Pandas (Data Analysis)

## 1. Introduction to Pandas

Pandas is a Python library used for data analysis and data manipulation.

It helps us to:
- Read CSV and Excel files.
- Organize data in rows and columns.
- Filter and sort data.
- Calculate statistics.
- Add and update columns.
- Save processed data.

## 2. Installing Pandas

Installed Pandas using pip:

```bash
python -m pip install pandas --target D:\PythonPackages --no-cache-dir
```

Import Pandas:

```python
import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd
import numpy as np
```

## 3. Pandas Series

A Series is a one-dimensional labeled array.

Example:

```python
import pandas as pd

data = [10, 20, 30, 40]
s = pd.Series(data)

print(s)
```

## 4. Pandas DataFrame

A DataFrame is a two-dimensional data structure containing rows and columns.

Example:

```python
data = {
    "Name": ["Khushi", "Riya", "Neha"],
    "City": ["Rajkot", "Surat", "Ahmedabad"],
    "Budget": [25000, 30000, 40000]
}

df = pd.DataFrame(data)

print(df)
```

## 5. Reading CSV Files

The `read_csv()` function is used to read CSV files.

```python
df = pd.read_csv("ads_data.csv")
print(df)
```

## 6. Exploring Data

### head()

Displays the first 5 rows.

```python
df.head()
```

### tail()

Displays the last 5 rows.

```python
df.tail()
```

### info()

Displays information about the DataFrame.

```python
df.info()
```

### describe()

Displays statistical information about numerical columns.

```python
print(df.describe())
```

### shape

Returns the number of rows and columns.

```python
print(df.shape)
```

### columns

Displays all column names.

```python
print(df.columns)
```

### dtypes

Displays data types of columns.

```python
print(df.dtypes)
```

## 7. Selecting Columns

Select a single column:

```python
print(df["campaign"])
```

Select multiple columns:

```python
print(df[["campaign", "clicks"]])
```

## 8. Selecting Rows Using loc and iloc

### loc

Selects rows and columns using labels.

```python
print(df.loc[0, "campaign"])
```

### iloc

Selects rows and columns using integer positions.

```python
print(df.iloc[0, 1])
```

## 9. Filtering Rows

Filtering is used to select rows based on conditions.

Example:

```python
result = df[df["clicks"] > 100]
print(result)
```

Multiple conditions:

```python
result = df[
    (df["clicks"] > 100) &
    (df["spend"] > 1000)
]

print(result)
```

## 10. Sorting Data

The `sort_values()` function sorts data.

```python
result = df.sort_values(
    by="clicks",
    ascending=False
)

print(result)
```

## 11. Unique Values and Value Counts

### unique()

Returns unique values from a column.

```python
print(df["campaign"].unique())
```

### value_counts()

Counts how many times each unique value appears.

```python
print(df["campaign"].value_counts())
```

## 12. GroupBy

The `groupby()` function groups rows based on a column.

Example: Total clicks for each campaign.

```python
result = df.groupby("campaign")["clicks"].sum()

print(result)
```

### Top 5 Campaigns by Clicks

```python
top5 = df.groupby("campaign")["clicks"].sum().sort_values(
    ascending=False
).head(5)

print(top5)
```

Explanation:
- `groupby()` groups campaigns.
- `sum()` calculates total clicks.
- `sort_values()` sorts the results.
- `ascending=False` sorts from highest to lowest.
- `head(5)` displays the top 5 campaigns.

## 13. Adding New Columns

We can add a new column by assigning values to a new column name.

### CTR (Click Through Rate)

Formula:

CTR = (Clicks / Impressions) × 100

```python
df["CTR"] = (df["clicks"] / df["impressions"]) * 100
```

### CPC (Cost Per Click)

Formula:

CPC = Spend / Clicks

```python
df["CPC"] = np.where(
    df["clicks"] > 0,
    df["spend"] / df["clicks"],
    0
)
```

### Cost Per Conversion

Formula:

Cost Per Conversion = Spend / Conversions

```python
df["cost_per_conversion"] = np.where(
    df["conversions"] > 0,
    df["spend"] / df["conversions"],
    0
)
```

## 14. Finding Rows with Zero Conversions

We can filter rows where conversions are equal to zero.

```python
zero_conversion = df[df["conversions"] == 0]

print(zero_conversion)
```

## 15. Saving Processed Data

The `to_csv()` function saves the processed DataFrame into a CSV file.

```python
df.to_csv("ads_processed.csv", index=False)
```

The processed data is saved in `ads_processed.csv`.

## 16. Practical Project – Ads Data Analysis

### Objective

Analyze advertising campaign data using Pandas.

### Dataset

File name: `ads_data.csv`

Columns:
- campaign
- date
- impressions
- clicks
- spend
- conversions

### Complete Program

```python
import sys
import os

sys.path.append(r"D:\PythonPackages")

import pandas as pd
import numpy as np

file_path = os.path.join(
    os.path.dirname(__file__),
    "ads_data.csv"
)

df = pd.read_csv(file_path)

print("DATA INFORMATION:")
df.info()

print("DATA DESCRIPTION:")
print(df.describe())

top5 = df.groupby("campaign")["clicks"].sum().sort_values(
    ascending=False
).head(5)

print("TOP 5 CAMPAIGNS BY CLICKS:")
print(top5)

avg_cpc = df["spend"].sum() / df["clicks"].sum()

print("AVERAGE CPC:", round(avg_cpc, 2))

df["CPC"] = np.where(
    df["clicks"] > 0,
    df["spend"] / df["clicks"],
    0
)

df["CTR"] = np.where(
    df["impressions"] > 0,
    (df["clicks"] / df["impressions"]) * 100,
    0
)

df["cost_per_conversion"] = np.where(
    df["conversions"] > 0,
    df["spend"] / df["conversions"],
    0
)

zero_conversion = df[df["conversions"] == 0]

print("ROWS WITH ZERO CONVERSIONS:")
print(zero_conversion)

df.to_csv("ads_processed.csv", index=False)

print("Processed data saved successfully!")
```

## 17. Interview Questions and Answers

### Q1. Difference between loc and iloc?

**Answer:**

- `loc` selects data using labels.
- `iloc` selects data using integer positions.

### Q2. How do you filter rows in Pandas?

**Answer:**

We use conditions to filter specific rows.

Example:

```python
df[df["Budget"] > 20000]
```

### Q3. What does value_counts() do?

**Answer:**

It counts how many times each unique value appears in a column.

### Q4. How do you add a new column?

**Answer:**

We can add a new column by assigning values to a new column name.

Example:

```python
df["CTR"] = (df["clicks"] / df["impressions"]) * 100
```
