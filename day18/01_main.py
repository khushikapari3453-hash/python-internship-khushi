import sys
sys.path.append(r"D:\PythonPackages")

import requests
import xml.etree.ElementTree as ET

# Enter sitemap URL
sitemap_url = input("Enter Sitemap URL: ")

all_urls = []
visited_sitemaps = set()


def fetch_sitemap(url):

    # Avoid checking same sitemap again
    if url in visited_sitemaps:
        return

    visited_sitemaps.add(url)

    print("\nFetching:", url)

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        # Parse XML
        root = ET.fromstring(response.content)

        # Get root tag without namespace
        root_tag = root.tag.split("}")[-1]

        # Check Sitemap Index
        if root_tag == "sitemapindex":

            print("Sitemap Index Found!")

            for sitemap in root:

                loc = sitemap.find("{*}loc")

                if loc is not None and loc.text:
                    child_sitemap = loc.text.strip()

                    # Fetch child sitemap
                    fetch_sitemap(child_sitemap)

        # Check Normal Sitemap
        elif root_tag == "urlset":

            print("Normal Sitemap Found!")

            for page in root:

                loc = page.find("{*}loc")

                if loc is not None and loc.text:

                    page_url = loc.text.strip()

                    if page_url not in all_urls:
                        all_urls.append(page_url)

        else:
            print("Unknown Sitemap Format!")

    except requests.exceptions.RequestException as e:
        print("Request Error:", e)

    except ET.ParseError:
        print("Invalid XML File:", url)


# Start sitemap checking
fetch_sitemap(sitemap_url)


# Print all URLs
print("\n========== ALL SITEMAP URLs ==========")

for index, url in enumerate(all_urls, start=1):
    print(index, url)


# Final Summary
print("\n========== SUMMARY ==========")

print("Total Sitemaps Checked:", len(visited_sitemaps))
print("Total URLs Found:", len(all_urls))
