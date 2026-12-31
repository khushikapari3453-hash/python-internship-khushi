#Read robots.txt and print the disallow rules and the sitemap location. Check whether a given URL
#is allowed using robotparser.

import sys
sys.path.append(r"D:\PythonPackages")

import urllib.robotparser
import requests

# Enter website URL
website_url = input("Enter Website URL: ")

# Remove trailing slash
website_url = website_url.rstrip("/")

# Create robots.txt URL
robots_url = website_url + "/robots.txt"

# Create RobotFileParser
rp = urllib.robotparser.RobotFileParser()

rp.set_url(robots_url)

try:
    # Read robots.txt
    response = requests.get(robots_url, timeout=10)
    response.raise_for_status()

    robots_content = response.text

    rp.parse(robots_content.splitlines())

    print("\n========== ROBOTS.TXT AUDIT ==========")

    # Print Disallow rules
    print("\nDisallow Rules:")

    disallow_count = 0
    current_agent = "*"

    for line in robots_content.splitlines():

        line = line.strip()

        if line.startswith("#") or not line:
            continue

        if ":" not in line:
            continue

        key, value = line.split(":", 1)

        key = key.strip().lower()
        value = value.strip()

        if key == "user-agent":
            current_agent = value

        elif key == "disallow" and value:

            print(
                "User-agent:", current_agent,
                "| Disallow:", value
            )

            disallow_count += 1

    if disallow_count == 0:
        print("No Disallow rules found.")

    # Print Sitemap location
    print("\nSitemap Locations:")

    sitemaps = rp.site_maps()

    if sitemaps:
        for sitemap in sitemaps:
            print(sitemap)
    else:
        print("No Sitemap found.")

    # Check URL permission
    check_url = input("\nEnter URL to check: ")

    user_agent = input("Enter User-Agent (e.g. Googlebot): ")

    allowed = rp.can_fetch(user_agent, check_url)

    print("\n========== URL PERMISSION ==========")

    if allowed:
        print("ALLOWED:", check_url)
    else:
        print("BLOCKED:", check_url)

except requests.exceptions.RequestException as e:

    print("Robots.txt Request Error:", e)
