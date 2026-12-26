import sys
sys.path.append(r"D:\PythonPackages")

import requests
from bs4 import BeautifulSoup

url=input("enter url:")

headers={"User-Agent":"Mozila/5.0"}

try:
    response=requests.get(url,headers=headers,timeout=10)

    response.raise_for_status()

    soup=BeautifulSoup(response.text,"html.parser")

    title=soup.find("title")

    description=soup.find("meta",attrs={"name":"description"})

    canonical=soup.find("meta",attrs={"rel":"canonical"})

    robots=soup.find("meta",attrs={"name":"robots"})

    print("\n===== SEO PAGE DETAILS =====")

    print("Page Title:",title.get_text(strip=True) if title else "Not Found")

    print("Meta Description:",description.get("content") if description else "Not Found")

    print("Canonical URL:",canonical.get("href") if canonical else "Not Found")

    print("Robots Meta Tages:",robots.get("content0") if robots else "Not Found")

except requests.exceptions.RequestException as e:
    print("Website error:",e)