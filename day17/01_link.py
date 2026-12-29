import sys
sys.path.append(r"D:\PythonPackages")

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = input("Enter website URL: ")

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Collect all links
    links = soup.find_all("a", href=True)

    all_links = []

    for link in links:

        href = link["href"].strip()

        # Convert relative URL to absolute URL
        full_url = urljoin(response.url, href)

        # Add link to list
        all_links.append(full_url)

    # Remove duplicate links
    unique_links = list(dict.fromkeys(all_links))

    print("\n========== ALL UNIQUE LINKS ==========")

    for link in unique_links:
        print(link)

    print("\n========== SUMMARY ==========")
    print("Total Links:", len(all_links))
    print("Unique Links:", len(unique_links))
    print("Duplicate Links:", len(all_links) - len(unique_links))

except requests.exceptions.RequestException as e:
    print("Error:", e)