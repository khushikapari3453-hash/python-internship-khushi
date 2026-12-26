
import sys
sys.path.append(r"D:\PythonPackages")

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

url = input("Enter URL: ")

headers = {"User-Agent": "Mozilla/5.0"}

try:

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    links = soup.find_all("a", href=True)

    internal_links = []
    external_links = []

    website_domain = urlparse(url).netloc

    for link in links:

        href = link.get("href")

        full_url = urljoin(url, href)

        link_domain = urlparse(full_url).netloc

        if link_domain == website_domain:
            internal_links.append(full_url)

        elif link_domain:
            external_links.append(full_url)

    print("\n========== LINK AUDIT SUMMARY ==========")

    print("Website:", url)
    print("Total Links:", len(links))
    print("Total Internal Links:", len(internal_links))
    print("Total External Links:", len(external_links))

    print("\n--- Internal Links ---")

    for link in internal_links:
        print(link)

    print("\n--- External Links ---")

    for link in external_links:
        print(link)

    print("\n========== AUDIT COMPLETED ==========")

except requests.exceptions.RequestException as e:
    print("Website Error:", e)
