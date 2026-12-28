
import sys
sys.path.append(r"D:\PythonPackages")

import csv
import requests
import time
import os
from bs4 import BeautifulSoup


# File paths
folder_path = os.path.dirname(os.path.abspath(__file__))

input_file = os.path.join(folder_path, "url.csv")
output_file = os.path.join(folder_path, "seo_audit.csv")


# User-Agent header
headers = {
    "User-Agent": "Mozilla/5.0"
}

results = []


# Read URLs from CSV file
with open(input_file, "r", newline="", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    for row in reader:

        url = row["url"].strip()

        print("\nAuditing:", url)

        try:

            # Send request
            response = requests.get(
                url,
                headers=headers,
                timeout=10
            )

            status_code = response.status_code

            response.raise_for_status()

            # Parse HTML
            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )


            # Get page title
            title_tag = soup.find("title")

            if title_tag:
                title = title_tag.get_text(strip=True)
            else:
                title = ""

            title_length = len(title)


            # Get meta description
            meta = soup.find(
                "meta",
                attrs={"name": "description"}
            )

            if meta:
                meta_description = meta.get("content", "").strip()
            else:
                meta_description = ""

            description_length = len(meta_description)


            # Count H1 tags
            h1_tags = soup.find_all("h1")

            h1_count = len(h1_tags)


            # Count images with missing alt
            images = soup.find_all("img")

            images_missing_alt = 0

            for img in images:

                alt = img.get("alt")

                if not alt or not alt.strip():
                    images_missing_alt += 1


            # Count words
            for tag in soup(["script", "style", "noscript"]):
                tag.decompose()

            page_text = soup.get_text(
                separator=" ",
                strip=True
            )

            word_count = len(page_text.split())


            # Check SEO issues
            issues = []


            # Check title length
            if title_length == 0:
                issues.append("Missing Title")

            elif title_length > 60:
                issues.append("Title too long")

            elif title_length < 30:
                issues.append("Title too short")


            # Check meta description
            if description_length == 0:
                issues.append("Missing Meta Description")

            elif description_length > 160:
                issues.append("Meta Description too long")

            elif description_length < 70:
                issues.append("Meta Description too short")


            # Check H1
            if h1_count == 0:
                issues.append("Missing H1")

            elif h1_count > 1:
                issues.append("Multiple H1 tags")


            # Check images missing alt
            if images_missing_alt > 0:
                issues.append("Images missing alt text")


            # Convert issues list into string
            issues_text = "; ".join(issues)


            # Store successful result
            results.append({
                "url": url,
                "status_code": status_code,
                "title": title,
                "title_length": title_length,
                "meta_description": meta_description,
                "description_length": description_length,
                "h1_count": h1_count,
                "images_missing_alt": images_missing_alt,
                "word_count": word_count,
                "issues": issues_text
            })


            print("Status:", status_code)
            print("Title:", title)
            print("H1 Count:", h1_count)
            print("Issues:", issues_text if issues_text else "No issues found")


        except requests.exceptions.RequestException as e:

                print("Error:", e)

                results.append({
                    "url": url,
                    "status_code": "",
                    "title": "",
                    "title_length": 0,
                    "meta_description": "",
                    "description_length": 0,
                    "h1_count": 0,
                    "images_missing_alt": 0,
                    "word_count": 0,
                    "issues": f"Error: {str(e)}"
                })

# Wait 2 seconds between requests
time.sleep(2)


# Save results to CSV
fieldnames = [
    "url",
    "status_code",
    "title",
    "title_length",
    "meta_description",
    "description_length",
    "h1_count",
    "images_missing_alt",
    "word_count",
    "issues"
]


with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()

    writer.writerows(results)


# Final summary
print("\n========== SEO AUDIT COMPLETED ==========")
print("Total URLs:", len(results))
print("Report saved:", output_file)
