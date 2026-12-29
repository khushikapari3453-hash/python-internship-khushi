import sys
sys.path.append(r"D:\PythonPackages")

import requests
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

url = input("Enter website URL: ")

try:
    # Get main website HTML
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all links
    links = soup.find_all("a", href=True)

    all_links = []

    for link in links:

        href = link["href"].strip()

        # Convert relative URL to absolute URL
        full_url = urljoin(response.url, href)

        # Only keep HTTP and HTTPS links
        if urlparse(full_url).scheme in ("http", "https"):
            all_links.append(full_url)

    # Remove duplicate links
    unique_links = list(dict.fromkeys(all_links))

    print("\n========== LINK STATUS AUDIT ==========")

    # Table heading
    print("-" * 120)
    print(f"{'LINK':<45} {'STATUS':<10} {'FINAL URL':<45} {'REDIRECTS':<10}")
    print("-" * 120)

    results = []

    # Check each link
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

            results.append({
                "link": link,
                "status": status,
                "final_url": final_url,
                "redirect_count": redirect_count
            })

            result.close()

        except requests.exceptions.RequestException as e:

            results.append({
                "link": link,
                "status": "Error",
                "final_url": "-",
                "redirect_count": "-"
            })

        time.sleep(1)

    # Print table
    for item in results:

        print(
            f"{item['link'][:44]:<45} "
            f"{str(item['status']):<10} "
            f"{item['final_url'][:44]:<45} "
            f"{str(item['redirect_count']):<10}"
        )

    print("-" * 120)

    print("\nTotal Links:", len(unique_links))
    print("Checked Links:", len(results))

except requests.exceptions.RequestException as e:
    print("Website Error:", e)