#Check each URL's status code and report non-200 URLs found in the sitemap.

import sys
sys.path.append(r"D:\PythonPackages")


import requests
import xml.etree.ElementTree as ET
import time

sitemap_url = input("Enter Sitemap URL: ")

all_urls = []
visited_sitemaps = set()


# Function to fetch sitemap
def fetch_sitemap(url):

    if url in visited_sitemaps:
        return

    visited_sitemaps.add(url)

    print("Fetching Sitemap:", url)

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        root = ET.fromstring(response.content)

        root_tag = root.tag.split("}")[-1]

        # Sitemap Index
        if root_tag == "sitemapindex":

            for sitemap in root:

                loc = sitemap.find("{*}loc")

                if loc is not None and loc.text:

                    child_sitemap = loc.text.strip()

                    fetch_sitemap(child_sitemap)

        # Normal Sitemap
        elif root_tag == "urlset":

            for page in root:

                loc = page.find("{*}loc")

                if loc is not None and loc.text:

                    page_url = loc.text.strip()

                    if page_url not in all_urls:
                        all_urls.append(page_url)

    except requests.exceptions.RequestException as e:
        print("Sitemap Request Error:", e)

    except ET.ParseError:
        print("Invalid XML:", url)


# Fetch all sitemap URLs
fetch_sitemap(sitemap_url)


# Check status codes
results = []
non_200_urls = []

print("\nChecking URL Status Codes...")

for url in all_urls:

    try:
        response = requests.get(
            url,
            allow_redirects=True,
            timeout=15,
            stream=True
        )

        status = response.status_code
        final_url = response.url

        data = {
            "url": url,
            "status": status,
            "final_url": final_url
        }

        results.append(data)

        # Store non-200 URLs
        if status != 200:
            non_200_urls.append(data)

        response.close()

    except requests.exceptions.RequestException as e:

        data = {
            "url": url,
            "status": "Error",
            "final_url": "-"
        }

        results.append(data)
        non_200_urls.append(data)

    print("Checked:", url)

    time.sleep(1)


# Print Non-200 Report
print("\n========== NON-200 URL REPORT ==========")

print("-" * 110)

print(
    f"{'URL':<55} "
    f"{'STATUS':<12} "
    f"{'FINAL URL':<40}"
)

print("-" * 110)

for item in non_200_urls:

    print(
        f"{item['url'][:54]:<55} "
        f"{str(item['status']):<12} "
        f"{item['final_url'][:39]:<40}"
    )

print("-" * 110)


# Summary
print("\n========== SUMMARY ==========")

print("Total Sitemap URLs:", len(all_urls))
print("Checked URLs:", len(results))
print("Non-200 URLs:", len(non_200_urls))
print("200 OK URLs:", len(results) - len(non_200_urls))
