
import sys
sys.path.append(r"D:\PythonPackages")

import requests
import time
from bs4 import BeautifulSoup

urls = [
    "https://quotes.toscrape.com/",
    "https://books.toscrape.com/",
    "https://example.com/"
]

headers = {
    "User-Agent": "Mozilla/5.0"
}

for url in urls:

    print("\nChecking:", url)

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        title = soup.find("title")

        if title:
            print("Page Title:", title.get_text(strip=True))
        else:
            print("Page Title: Not Found")

        print("Status: Success")

    except requests.exceptions.RequestException as e:

        print("Status: Failed")
        print("Error:", e)

    time.sleep(2)

print("\nAll URLs Checked Successfully!")
