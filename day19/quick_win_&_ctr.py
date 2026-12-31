import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd

data = {
    "Keyword": [
        "SEO Services",
        "Web Design",
        "Digital Marketing",
        "Python Course",
        "Website Development"
    ],
    "Clicks": [100, 80, 60, 40, 50],
    "Impressions": [1000, 800, 1200, 500, 600],
    "Position": [5, 12, 15, 8, 18]
}

df = pd.DataFrame(data)

# Calculate CTR
df["CTR"] = (df["Clicks"] / df["Impressions"]) * 100

print("Search Console Report:")
print(df)

# Find Quick Win Keywords
quick_wins = df[
    (df["Position"] >= 11) &
    (df["Position"] <= 20)
]

print("\nQuick Win Keywords:")
print(quick_wins)

# Save report
df.to_csv("search_console_report.csv", index=False)

quick_wins.to_csv("quick_win_keywords.csv", index=False)

print("\nCSV files saved successfully!")