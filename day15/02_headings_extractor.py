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

    #H1 tags
    h1_tags=soup.find_all("h1")

    #H2 tags
    h2_tags=soup.find_all("h2")

    #print h1 headings
    for h1 in h1_tags:
        print(h1.get_text(strip=True))

    #print h2 headings
    for h2 in h2_tags:
        print(h2.get_text(strip=True))

    h1_count=len(h1_tags) 

    print("total h1 tags:",h1_count)

except requests.exceptions.RequestException as e:
    print("website error:",e)  

    