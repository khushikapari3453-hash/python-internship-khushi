import sys
sys.path.append(r"D:\PythonPackages")

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

url = input("Enter website URL: ")

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    base_domain = urlparse(response.url).netloc

    internal_links = []
    external_links = []

    links = soup.find_all("a", href=True)

    for link in links:

        href = link["href"].strip()

        # Convert relative link into full URL
        full_url = urljoin(response.url, href)

        # Separate domain
        domain = urlparse(full_url).netloc

        if not domain:
            continue

        # Check internal or external
        if domain == base_domain:
            internal_links.append(full_url)
        else:
            external_links.append(full_url)

    print("\n========== LINK AUDIT ==========")

    print("\nInternal Links:")
    for link in internal_links:
        print(link)

    print("\nExternal Links:")
    for link in external_links:
        print(link)

    print("\n========== SUMMARY ==========")
    print("Total Links:", len(links))
    print("Internal Links:", len(internal_links))
    print("External Links:", len(external_links))

except requests.exceptions.RequestException as e:
    print("Error:", e)