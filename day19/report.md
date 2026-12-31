# Day 19 – Pandas Data Analysis & Google Search Console

## Objective
To learn data analysis using Pandas and work with Google Search Console data. Perform grouping, merging, pivot tables, missing value handling, date analysis, and SEO keyword analysis.

## Topics Covered

### 1. GroupBy and Aggregation
- Used `groupby()` to group data based on columns.
- Used aggregation functions:
  - `sum()` – Calculates total values.
  - `mean()` – Calculates average values.
  - `count()` – Counts records.

### 2. Merge and Join
- Used `merge()` to combine two DataFrames using a common column.
- Used `join()` to combine DataFrames based on their indexes.

### 3. Pivot Table
- Used `pivot_table()` to summarize and analyze data.
- Grouped data and calculated totals and averages.

### 4. Handling Missing Values
- Used `fillna()` to replace missing values.
- Used `dropna()` to remove rows or columns containing missing values.

### 5. Date and Time Analysis
- Converted text columns into datetime format using `pd.to_datetime()`.
- Extracted:
  - Year
  - Month
  - Day
  - Day name
  - Week number
- Used `resample()` to analyze weekly and monthly data.

### 6. Google Search Console Analysis

Learned important SEO metrics:

- **Clicks:** Number of times users clicked a website in Google Search.
- **Impressions:** Number of times a website appeared in search results.
- **CTR:** Click-through rate.
- **Position:** Average ranking position in Google Search.

CTR Formula:

`CTR = (Clicks / Impressions) × 100`

### 7. Search Console CSV Cleaning
- Loaded CSV data using `pd.read_csv()`.
- Removed the percentage sign (%) from CTR values.
- Converted Clicks, Impressions, CTR, and Position into numeric values using `pd.to_numeric()`.
- Checked missing values using `isnull().sum()`.
- Saved cleaned data using `to_csv()`.

### 8. Top 20 Queries by Clicks
- Sorted queries by Clicks in descending order.
- Selected the top 20 queries using `head(20)`.
- Saved the result in `top_20_queries.csv`.

### 9. Top 20 Pages by Impressions
- Sorted pages by Impressions in descending order.
- Selected the top 20 pages.
- Saved the result in `top_20_pages.csv`.

### 10. Quick Win Keywords
- Selected queries with average position between 11 and 20.
- Filtered queries with more than 100 impressions.
- Sorted results by Impressions in descending order.
- Saved the result in `quick_win_keywords.csv`.

### 11. Low CTR Keywords
- Selected queries with more than 100 impressions.
- Filtered queries with CTR below 2%.
- Sorted results by Impressions in descending order.
- Saved the result in `low_ctr.csv`.

## Files Created

1. `01_search_console.py`
2. `search_console.csv`
3. `cleaned_search_console.csv`
4. `top_20_queries.csv`
5. `top_20_pages.csv`
6. `quick_win_keywords.csv`
7. `low_ctr.csv`

## Interview Questions and Answers

**Q1. What does groupby do?**

Answer: `groupby()` is used to group data based on one or more columns and perform calculations like sum, mean, and count.

**Q2. Why are position 11 to 20 queries valuable?**

Answer: These queries are close to Google's first page. With SEO improvements, they can move into the top 10 positions and get more clicks and traffic.

**Q3. How do you merge two DataFrames?**

Answer: We use the `merge()` function in Pandas to combine two DataFrames based on a common column.

Example:
```python
merged_df = pd.merge(df1, df2, on="Campaign", how="inner")
```

**Q4. How do you convert text to numbers in a column?**

Answer: We use `pd.to_numeric()` to convert text values into numeric values.

Example:
```python
df["Clicks"] = pd.to_numeric(df["Clicks"], errors="coerce")
```

`errors="coerce"` converts invalid values into NaN.

## Conclusion

On Day 19, I learned how to analyze and clean data using Pandas. I practiced grouping, merging, joining, pivot tables, handling missing values, and date analysis. I also learned how to analyze Google Search Console data, identify top queries, find quick-win keywords, and detect low-CTR keywords. Finally, I saved the analysis results into separate CSV files.