
import sys
sys.path.append(r"D:\PythonPackages")

import pandas as pd

from campaign_utils import calculate_ctr, calculate_cpc


class CampaignReport:

    def __init__(self, file_path):
        self.file_path = file_path

    def generate_report(self):

        try:
            df = pd.read_csv(self.file_path)

            required = [
                "campaign", "spend", "clicks",
                "conversions", "impressions"
            ]

            if not all(col in df.columns for col in required):
                print("Error: Missing required columns.")
                return

            if df.empty:
                print("CSV file is empty.")
                return

            # Check numeric columns
            numeric_columns = [
                "spend", "clicks", "conversions", "impressions"
            ]

            for col in numeric_columns:
                df[col] = pd.to_numeric(df[col], errors="raise")

            if (df[numeric_columns] < 0).any().any():
                print("Error: Negative values are not allowed.")
                return

            # Total calculations
            total_spend = df["spend"].sum()
            total_clicks = df["clicks"].sum()
            total_conversions = df["conversions"].sum()
            total_impressions = df["impressions"].sum()

            # Overall CTR
            overall_ctr = calculate_ctr(
                total_clicks, total_impressions
            )

            # Calculate CPC
            df["CPC"] = df.apply(
                lambda row: calculate_cpc(
                    row["spend"], row["clicks"]
                ),
                axis=1
            )

            # Best campaign
            best = df.loc[df["conversions"].idxmax()]

            # Worst campaign
            valid = df.dropna(subset=["CPC"])

            if not valid.empty:
                worst = valid.loc[valid["CPC"].idxmax()]
                worst_name = worst["campaign"]
                worst_cpc = worst["CPC"]
            else:
                worst_name = "Not available"
                worst_cpc = None

            # Terminal report
            print("\n===== CAMPAIGN REPORT =====")
            print("Total Spend:", total_spend)
            print("Total Clicks:", total_clicks)
            print("Total Conversions:", total_conversions)
            print("Overall CTR:", round(overall_ctr, 2), "%")

            print("\nBest Campaign:")
            print(best["campaign"])
            print("Conversions:", best["conversions"])

            print("\nWorst Campaign by CPC:")
            print(worst_name)
            print("CPC:", worst_cpc)

            # Summary CSV
            summary = pd.DataFrame({
                "Metric": [
                    "Total Spend",
                    "Total Clicks",
                    "Total Conversions",
                    "Overall CTR",
                    "Best Campaign",
                    "Worst Campaign by CPC"
                ],
                "Value": [
                    total_spend,
                    total_clicks,
                    total_conversions,
                    round(overall_ctr, 2),
                    best["campaign"],
                    worst_name
                ]
            })

            summary.to_csv("summary_report.csv", index=False)

            print("\nSummary saved successfully!")

        except FileNotFoundError:
            print("Error: CSV file not found.")

        except pd.errors.EmptyDataError:
            print("Error: CSV file is empty.")

        except (ValueError, TypeError) as e:
            print("Invalid CSV data:", e)


if __name__ == "__main__":

    path = input("Enter CSV file path: ")

    report = CampaignReport(path)

    report.generate_report()
