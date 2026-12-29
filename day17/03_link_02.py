
import sys
sys.path.append(r"D:\PythonPackages")

import requests
import time
import csv
import os
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

url = input("Enter website URL: ")

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    links = soup.find_all("a", href=True)

    all_links = []

    for link in links:

        href = link["href"].strip()

        full_url = urljoin(response.url, href)

        if urlparse(full_url).scheme in ("http", "https"):
            all_links.append(full_url)

    # Remove duplicates
    unique_links = list(dict.fromkeys(all_links))

    results = []
    broken_links = []

    print("\nChecking all links...")

    for link in unique_links:

        try:
            result = requests.get(
                link,
                allow_redirects=True,
                timeout=10,
                stream=True
            )

            status = result.status_code
            final_url = result.url
            redirect_count = len(result.history)

            issues = []

            # Check broken links
            if status in (404, 410) or 500 <= status <= 599:
                issues.append("Broken Link")

            # Check long redirect chains
            if redirect_count > 1:
                issues.append("Long Redirect Chain")

            if not issues:
                issues.append("OK")

            data = {
                "link": link,
                "status": status,
                "final_url": final_url,
                "redirect_count": redirect_count,
                "issues": ", ".join(issues)
            }

            results.append(data)

            # Store only broken links
            if "Broken Link" in issues:
                broken_links.append(data)

            result.close()

        except requests.exceptions.RequestException:
            data = {
                "link": link,
                "status": "Error",
                "final_url": "-",
                "redirect_count": "-",
                "issues": "Request Error"
            }

            results.append(data)

        time.sleep(1)

    # Print results
    print("\n========== LINK AUDIT REPORT ==========")

    print("-" * 120)

    print(
        f"{'LINK':<35} "
        f"{'STATUS':<10} "
        f"{'REDIRECTS':<12} "
        f"{'ISSUES':<25}"
    )

    print("-" * 120)

    for item in results:

        print(
            f"{item['link'][:34]:<35} "
            f"{str(item['status']):<10} "
            f"{str(item['redirect_count']):<12} "
            f"{item['issues']:<25}"
        )

    print("-" * 120)

    # Summary
    broken_count = 0
    long_redirect_count = 0

    for item in results:

        if item["issues"] != "Request Error":

            if item["status"] in (404, 410):
                broken_count += 1

            elif isinstance(item["status"], int) and 500 <= item["status"] <= 599:
                broken_count += 1

            if isinstance(item["redirect_count"], int):
                if item["redirect_count"] > 1:
                    long_redirect_count += 1

    print("\n========== SUMMARY ==========")
    print("Total Links:", len(unique_links))
    print("Broken Links:", broken_count)
    print("Long Redirect Chains:", long_redirect_count)

    # Save CSV files in the same folder as this Python file
    folder_path = os.path.dirname(os.path.abspath(__file__))

    all_file = os.path.join(folder_path, "all_links.csv")
    broken_file = os.path.join(folder_path, "broken_links.csv")

    fieldnames = [
        "link",
        "status",
        "final_url",
        "redirect_count",
        "issues"
    ]

    # Save all links
    with open(all_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    # Save broken links
    with open(broken_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(broken_links)

    print("\n========== CSV FILES SAVED ==========")
    print("1. all_links.csv")
    print("2. broken_links.csv")

except requests.exceptions.RequestException as e:
    print("Website Error:", e)
