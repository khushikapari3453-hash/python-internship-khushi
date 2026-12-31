#Use a Search Console queries export (or the mentor's sample CSV). Load and clean it (remove % sign in CTR, convert to numbers).
#Find top 20 queries by clicks, top 20 pages by impressions
#Quick wins list: queries with position between 11 and 20 and impressions above 100, sorted by impressions.
#Low CTR list: queries with high impressions but CTR below 2 percent. Save all lists in separate CSV files.

import sys
sys.path.append(r"D:\PythonPackages")

import os
import pandas as pd

file_path = os.path.join(
    os.path.dirname(__file__),
    "search_console.csv"
)
# Load CSV
df = pd.read_csv(file_path)

print("========== ORIGINAL DATA ==========")
print(df)

# Remove percentage sign
df["CTR"] = df["CTR"].astype("string").str.replace(
    "%", "", regex=False
)

# Convert columns into numeric
columns = ["Clicks", "Impressions", "CTR", "Position"]

for column in columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )

# Sort by Clicks
top_queries = df.sort_values(
    by="Clicks",
    ascending=False
).head(20)

# Sort by Impressions
top_pages = df.sort_values(
    by="Impressions",
    ascending=False
).head(20)

# Find Quick Win Keywords
quick_wins = df[
    (df["Position"] >= 11) &
    (df["Position"] <= 20) &
    (df["Impressions"] > 100)
]

# Sort by Impressions
quick_wins = quick_wins.sort_values(
    by="Impressions",
    ascending=False
)

# Low CTR Keywords
low_ctr = df[
    (df["Impressions"] > 100) &
    (df["CTR"] < 2)
]

low_ctr = low_ctr.sort_values(
    by="Impressions",
    ascending=False
)

print("\n========== CLEANED DATA ==========")
print(df)

print("\n========== DATA TYPES ==========")
print(df.dtypes)

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Save cleaned CSV
df.to_csv(
    os.path.join(os.path.dirname(__file__), "cleaned_search_console.csv"),
    index=False
)

df.to_csv("cleaned_search_console.csv", index=False)

print("\nCleaned CSV file saved successfully!")

print("\n========== TOP 20 QUERIES BY CLICKS ==========")
print(top_queries)

# Save CSV
top_queries.to_csv(
    os.path.join(os.path.dirname(__file__), "top_20_queries.csv"),
    index=False
)

print("\nTop 20 Queries CSV saved successfully!")

print("\n========== TOP 20 PAGES BY IMPRESSIONS ==========")
print(top_pages)

# Save CSV
top_pages.to_csv(
    os.path.join(os.path.dirname(__file__), "top_20_pages.csv"),
    index=False
)

print("\nTop 20 Pages CSV saved successfully!")

print("\n========== QUICK WIN KEYWORDS ==========")
print(quick_wins)

# Save CSV
output_path = os.path.join(
    os.path.dirname(__file__),
    "quick_win_keywords.csv"
)

quick_wins.to_csv(output_path, index=False)

print("\nQuick Win CSV saved successfully!")

# Save CSV
output_path = os.path.join(
    os.path.dirname(__file__),
    "low_ctr.csv"
)

low_ctr.to_csv(output_path, index=False)

print("\n========== LOW CTR KEYWORDS ==========")
print(low_ctr)

print("\nLow CTR CSV files saved successfully!")