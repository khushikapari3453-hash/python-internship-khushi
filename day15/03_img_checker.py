
import sys
sys.path.append(r"D:\PythonPackages")

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = input("Enter URL: ")

headers = {"User-Agent": "Mozilla/5.0"}

try:

    response = requests.get(url, headers=headers, timeout=10)

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    images = soup.find_all("img")

    total_img = len(images)

    missing_alt_count = 0

    print("\nTotal Images:", total_img)

    for img in images:

        alt_text = img.get("alt")

        if not alt_text or not alt_text.strip():

            img_url = img.get("src")

            if img_url:
                img_url = urljoin(url, img_url)
            else:
                img_url = "Image URL not found"

            print("Image URL:", img_url)
            print("Alt Text: Missing or Empty")
            print("----------------------")

            missing_alt_count += 1

    print("\nTotal Images with Missing/Empty Alt:",
          missing_alt_count)

except requests.exceptions.RequestException as e:
    print("Website Error:", e)
