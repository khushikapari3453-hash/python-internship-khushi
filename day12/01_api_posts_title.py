import sys
sys.path.append(r"D:\PythonPackages")

import requests

url="https://jsonplaceholder.typicode.com/posts"

response=requests.get(url)

if response.status_code==200:
    data=response.json()

    for post in data[:5]:
        print("title:",post["title"])

else:
    print("API requst fail")