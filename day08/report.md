# Day 08 – File Handling and CSV

## 1. Topics Covered
- File handling using `open()`.
- File modes: `r`, `w`, `a`, and `r+`.
- Reading files using `read()`, `readline()`, and `readlines()`.
- Writing and appending data to files.
- Using the `with` statement.
- Relative and absolute file paths.
- Checking file existence using `os.path.exists()`.
- Working with `pathlib`.
- CSV file handling using the `csv` module.
- `csv.reader()` and `csv.writer()`.
- `csv.DictReader()` and `csv.DictWriter()`.

## 2. Practical Tasks Completed

### Task 1: Clean 50 Keywords
- Read keywords from `keywords.txt`.
- Used the `clean_keywords()` function from `utils.py`.
- Removed duplicate and empty keywords.
- Converted keywords to lowercase.
- Saved cleaned keywords in `cleaned_keywords.txt`.

### Task 2: Create 100 Leads
- Created `leads.csv`.
- Generated 100 sample lead records.
- Stored name, phone, city, service, and budget.
- Used `csv.DictWriter()` to write records.
- Used `csv.DictReader()` to read records.

### Task 3: Filter Hot Leads
- Read lead data from `leads.csv`.
- Filtered leads from Rajkot with a budget above ₹20,000.
- Saved matching leads in `hot_leads.csv`.

### Task 4: Generate Lead Summary
- Counted the number of leads per city.
- Counted the number of leads per service.
- Calculated the total budget.
- Used dictionaries and loops to generate the summary.

## 3. Theory Questions and Answers

**Q1. Why use the `with` statement?**

The `with` statement automatically closes a file after completing the operation. It makes file handling safer and easier.

**Q2. Difference between `w` and `a` mode?**

- `w` mode writes data and overwrites existing content.
- `a` mode adds new data at the end without deleting existing content.

**Q3. Why use `DictReader`?**

`csv.DictReader()` reads CSV rows as dictionaries. Column headers become dictionary keys, making data easy to access.

**Q4. What is `newline=''` used for in CSV?**

It prevents unwanted blank lines between CSV rows, especially when writing CSV files.

## 4. Python Concepts Practised
- File handling
- CSV operations
- Dictionaries
- Loops and conditions
- Type conversion using `int()`
- Data filtering
- Counting and calculating totals
- Reading and writing files
