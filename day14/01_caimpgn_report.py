import sys
import os

sys.path.append(r"D:\PythonPackages")

import pandas as pd

# Take CSV path from user
file_path = input("Enter campaign CSV file path: ")

try:
    # Read CSV file
    df = pd.read_csv(file_path)

    # Check required columns
    required_columns = [
        "campaign", "spend", "clicks",
        "conversions", "impressions"
    ]

    if not all(col in df.columns for col in required_columns):
        print("Error: CSV file has missing columns.")

    elif df.empty:
        print("Error: CSV file is empty.")

    else:
        # Calculate total values
        total_spend = df["spend"].sum()
        total_clicks = df["clicks"].sum()
        total_conversions = df["conversions"].sum()
        total_impressions = df["impressions"].sum()

        # Calculate overall CTR
        if total_impressions > 0:
            overall_ctr = (total_clicks / total_impressions) * 100
        else:
            overall_ctr = 0

        # Calculate CPC for each campaign
        df["CPC"] = df["spend"] / df["clicks"].replace(0, pd.NA)

        # Best campaign by conversions
        best_campaign = df.loc[df["conversions"].idxmax()]

        # Worst campaign by CPC
        valid_cpc = df.dropna(subset=["CPC"])

        if not valid_cpc.empty:
            worst_campaign = valid_cpc.loc[valid_cpc["CPC"].idxmax()]
            worst_cpc_name = worst_campaign["campaign"]
            worst_cpc_value = worst_campaign["CPC"]
        else:
            worst_cpc_name = "Not available"
            worst_cpc_value = 0

        # Print report
        print("\n===== CAMPAIGN REPORT =====")
        print("Total Spend:", total_spend)
        print("Total Clicks:", total_clicks)
        print("Total Conversions:", total_conversions)
        print("Overall CTR:", round(overall_ctr, 2), "%")

        print("\nBest Campaign:")
        print(best_campaign["campaign"])
        print("Conversions:", best_campaign["conversions"])

        print("\nWorst Campaign by CPC:")
        print(worst_cpc_name)
        print("CPC:", round(worst_cpc_value, 2))

        # Create summary report
        summary = pd.DataFrame({
            "Metric": [
                "Total Spend",
                "Total Clicks",
                "Total Conversions",
                "Overall CTR",
                "Best Campaign by Conversions",
                "Worst Campaign by CPC"
            ],
            "Value": [
                total_spend,
                total_clicks,
                total_conversions,
                round(overall_ctr, 2),
                best_campaign["campaign"],
                worst_cpc_name
            ]
        })

        # Save summary
        summary.to_csv("summary_report.csv", index=False)

        print("\nSummary saved to summary_report.csv")

except FileNotFoundError:
    print("Error: CSV file not found.")

except pd.errors.EmptyDataError:
    print("Error: CSV file is empty.")

except (ValueError, TypeError, KeyError) as e:
    print("Invalid CSV data:", e)
