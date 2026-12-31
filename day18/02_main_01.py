#Count URLs by first folder (/blog/, /services/, etc.) and show the result in a table.

import sys
sys.path.append(r"D:\PythonPackages")

import requests
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

sitemap_url = input("Enter Sitemap URL: ")

all_urls = []
visited_sitemaps = set()


# Function to fetch sitemap
def fetch_sitemap(url):

    if url in visited_sitemaps:
        return

    visited_sitemaps.add(url)

    print("Fetching:", url)

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        root = ET.fromstring(response.content)

        root_tag = root.tag.split("}")[-1]

        # Sitemap Index
        if root_tag == "sitemapindex":

            print("Sitemap Index Found!")

            for sitemap in root:

                loc = sitemap.find("{*}loc")

                if loc is not None and loc.text:

                    child_sitemap = loc.text.strip()

                    fetch_sitemap(child_sitemap)

        # Normal Sitemap
        elif root_tag == "urlset":

            print("Normal Sitemap Found!")

            for page in root:

                loc = page.find("{*}loc")

                if loc is not None and loc.text:

                    page_url = loc.text.strip()

                    if page_url not in all_urls:
                        all_urls.append(page_url)

    except requests.exceptions.RequestException as e:
        print("Request Error:", e)

    except ET.ParseError:
        print("Invalid XML:", url)


# Fetch sitemap
fetch_sitemap(sitemap_url)


# Group URLs by first folder
folder_count = {}

for url in all_urls:

    parsed_url = urlparse(url)

    path = parsed_url.path

    folders = path.strip("/").split("/")

    if folders and folders[0]:
        folder = folders[0]
    else:
        folder = "Homepage"

    if folder not in folder_count:
        folder_count[folder] = 0

    folder_count[folder] += 1


# Display table
print("\n========== URL COUNT BY FOLDER ==========")

print("-" * 40)

print(f"{'FOLDER':<25} {'TOTAL URLS':<12}")

print("-" * 40)

for folder, count in folder_count.items():

    print(f"{folder:<25} {count:<12}")

print("-" * 40)

print("Total URLs:", len(all_urls))
print("Total Folders:", len(folder_count))
