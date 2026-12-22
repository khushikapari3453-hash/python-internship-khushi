# Day 09 – Error Handling, Modules, Standard Library and JSON

## 1. Topics Covered

### Error Handling and Exceptions
- Difference between errors and exceptions.
- `try` and `except` blocks.
- `else` block.
- `finally` block.
- Common exceptions:
  - `ValueError`
  - `FileNotFoundError`
  - `ZeroDivisionError`
  - `KeyError`
- Using `raise` to raise exceptions manually.

### Modules and Packages
- What are modules and packages?
- Using `import`.
- Using `from ... import`.
- Creating custom Python modules.
- Reusing functions from another Python file.
- Understanding `if __name__ == "__main__":`.

### Python Standard Library
- `os` – Working with files and folders.
- `datetime` – Working with dates and times.
- `random` – Generating random numbers and selecting random items.
- `math` – Mathematical calculations.
- `collections.Counter` – Counting repeated items.

### JSON
- Introduction to JSON.
- `json.load()` – Reading JSON files.
- `json.dump()` – Writing JSON files.
- `json.loads()` – Converting JSON strings into Python objects.
- `json.dumps()` – Converting Python objects into JSON strings.
- `indent` – Formatting JSON data.
- Difference between JSON and Python dictionaries.

## 2. Practical Tasks Completed

### Task 1: Error Handling in Lead Summary
- Updated the lead summary script using exception handling.
- Handled missing CSV files using `FileNotFoundError`.
- Checked for empty CSV files.
- Checked whether required columns were present.
- Handled non-numeric budget values using `ValueError`.
- Displayed friendly error messages instead of crashing.

### Task 2: Client Data Management Using JSON
- Created data for 5 clients.
- Stored client name, city, and services.
- Used nested service lists.
- Saved client data in `clients.json` using `json.dump()`.
- Loaded client data using `json.load()`.
- Added a new client.
- Saved the updated data again.
- Successfully stored 6 clients in the JSON file.

### Task 3: Campaign Deadline Tracker
- Created a campaign deadline tracking program.
- Accepted campaign names and end dates from the user.
- Used the `datetime` module.
- Converted date strings into date objects.
- Calculated the number of days remaining.
- Marked overdue campaigns.
- Displayed a message when the deadline was today.
- Handled invalid date formats using `ValueError`.

### Task 4: Create a Custom Module
- Created `campaign_utils.py`.
- Created reusable functions:
  - `calculate_days_left()`
  - `campaign_status()`
- Imported functions into `main.py`.
- Used `from ... import`.
- Applied `if __name__ == "__main__":`.
- Practised code reusability and modular programming.

## 3. Theory Questions and Answers

**Q1. When does the `finally` block run?**

The `finally` block always executes after the try and except blocks, whether an exception occurs or not.

**Q2. How is JSON different from a dict?**

JSON is a data exchange format, while a dictionary is a Python data structure that stores data in key-value pairs.

**Q3. What does `__name__ == "__main__"` do?**

It checks whether a Python file is running directly or being imported into another file. The code inside this condition runs only when the file is executed directly.

**Q4. How do you convert a string to a date?**

We use `datetime.strptime()` to convert a date string into a date object.

Example:

```python
import datetime

date = datetime.datetime.strptime(
    "2026-12-22", "%Y-%m-%d"
).date()

print(date)
```

## 4. Python Concepts Practised

- Exception handling.
- File error handling.
- Custom modules and packages.
- Importing functions.
- Standard library modules.
- Date and time calculations.
- JSON data handling.
- Dictionaries and nested lists.
- Reusable functions.
- Input validation.
