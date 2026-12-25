# Day 14 – Revision, Practice, Test & Mini Project

## 1. Day 14 Objectives

- Revise Days 08 to 13.
- Practise Pandas exercises.
- Practise OOP exercises.
- Complete a 2-hour closed-notes test.
- Build a Campaign Report Generator mini project.
- Use classes, functions, exception handling, and Pandas.

## 2. Revision of Previous Topics

### Day 08 – File Handling and CSV
- File modes: `r`, `w`, `a`, `r+`.
- `read()`, `readline()`, `readlines()`.
- Writing and appending files.
- CSV handling using `csv.reader` and `csv.DictReader`.
- Using `with open()` to automatically close files.

### Day 09 – Error Handling, Modules and JSON
- `try`, `except`, `else`, `finally`.
- Common exceptions: `ValueError`, `FileNotFoundError`, `ZeroDivisionError`.
- Creating and importing modules.
- JSON functions: `load()`, `dump()`, `loads()`, `dumps()`.
- Using `if __name__ == "__main__"`.

### Day 10 – OOP Basics
- Classes and objects.
- Constructor `__init__()`.
- `self` keyword.
- Creating objects and accessing methods.

### Day 11 – Advanced OOP
- Inheritance.
- `super()` function.
- Method overriding.
- `@property` decorator.
- Composition.

### Day 12 – API Requests
- GET and POST methods.
- HTTP status codes.
- Using timeout.
- Passing query parameters.
- Handling JSON responses.

### Day 13 – Pandas
- Series and DataFrame.
- Reading CSV files using `read_csv()`.
- `head()`, `tail()`, `info()`.
- Filtering data.
- `loc` and `iloc`.
- `value_counts()`.
- `groupby()` and `sort_values()`.
- Saving data using `to_csv()`.

## 3. Online Practice

### Pandas Exercises
1. Display the first and last rows of a DataFrame.
2. Filter campaigns where clicks are greater than 150.
3. Calculate CTR for each campaign.
4. Group campaigns and calculate total clicks.
5. Sort campaigns by spending in descending order.

### OOP Exercises
1. Create a Student class.
2. Create a Campaign class with a constructor.
3. Implement inheritance using Employee and Manager.
4. Practise method overriding using a Payment class.
5. Create a Product class with a private price and property setter.

## 4. Two-Hour Closed-Notes Test

**Test pattern:**
- 15 theory questions.
- 5 coding problems.
- Topics: File Handling, Exceptions, OOP and Pandas.
- Total marks: 80.
- Duration: 120 minutes.

### Theory Topics
1. File modes: `r`, `w`, `a`.
2. Difference between `read()` and `readlines()`.
3. Use of `with open()`.
4. Difference between `csv.reader` and `csv.DictReader`.
5. `try` and `except`.
6. `finally` block.
7. `ValueError` and `FileNotFoundError`.
8. `raise` keyword.
9. Classes and objects.
10. `__init__()` and `self`.
11. Inheritance and `super()`.
12. Method overriding.
13. Series and DataFrame.
14. `loc` and `iloc`.
15. `groupby()`.

### Coding Problems
1. Read a leads CSV file, filter Rajkot leads, calculate total budget and save the result.
2. Divide two numbers using exception handling.
3. Create Campaign and SEOCampaign classes using inheritance.
4. Create a Product class with a private price and property setter.
5. Perform campaign calculations using Pandas and save processed data.

## 5. Mini Project – Campaign Report Generator

### Project Description

Created a Python application that reads campaign data from a CSV file and generates a campaign performance report.

### Input
A campaign CSV file containing:

- campaign
- spend
- clicks
- conversions
- impressions

### Output
The program displays:

1. Total Spend.
2. Total Clicks.
3. Total Conversions.
4. Overall CTR.
5. Best Campaign by Conversions.
6. Worst Campaign by CPC.

It also saves the results in `summary_report.csv`.

### Project Files

- `main.py` – Main program containing the CampaignReport class.
- `campaign_utils.py` – Reusable CTR and CPC functions.
- `ads_data.csv` – Input campaign data.
- `summary_report.csv` – Generated report.

### Concepts Used

- Classes and Objects.
- Constructor `__init__()`.
- User input using `input()`.
- Functions and modules.
- Pandas DataFrame.
- CSV reading and writing.
- Exception handling.
- `try` and `except`.
- `if __name__ == "__main__"`.

### Important Calculations

**CTR Formula:**

CTR = (Clicks / Impressions) × 100

**CPC Formula:**

CPC = Spend / Clicks

### Sample Results

Using the sample campaign data:

| Metric | Result |
|---|---:|
| Total Spend | 2900 |
| Total Clicks | 750 |
| Total Conversions | 105 |
| Total Impressions | 11200 |
| Overall CTR | 6.70% |
| Best Campaign | Google Ads |
| Worst Campaign by CPC | SEO |
| Highest CPC | 4.17 |

## 6. Theory Questions and Answers

### Q1. Explain try/except with an example.

`try/except` is used to handle errors in Python and prevent the program from crashing.

Example:

```python
try:
    num = int(input("Enter a number: "))
    print(100 / num)

except ValueError:
    print("Please enter a valid number.")

except ZeroDivisionError:
    print("Cannot divide by zero.")
```

### Q2. Why use classes in a report tool?

Classes help organize code and make it reusable. In the Campaign Report Generator, the `CampaignReport` class stores the file path and contains methods to generate reports and perform calculations.

### Q3. How does groupby help in reports?

`groupby()` groups data based on a particular column and helps calculate summaries for each group.

Example:

```python
top_campaigns = df.groupby("campaign")["clicks"].sum()
print(top_campaigns)
```

It calculates total clicks for each campaign.

### Q4. What bug took longest to fix this week?

The Pandas import error took the longest to fix. Python could not find Pandas because it was installed in a separate folder.

I fixed it by adding the package path:

```python
import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd
```
