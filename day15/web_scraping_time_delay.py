import sys
sys.path.append(r"D:\PythonPackages")

import requests
import time
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        text = quote.find("span", class_="text").get_text()
        author = quote.find("small", class_="author").get_text()

        print("Quote:", text)
        print("Author:", author)
        print("----------------")

        time.sleep(2)

except requests.exceptions.RequestException as e:
    print("Error:", e)