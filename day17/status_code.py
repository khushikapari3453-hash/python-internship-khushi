import sys
sys.path.append(r"D:\PythonPackages")
import requests

url = "https://example.com/"

try:
    response = requests.get(url, timeout=10)

    print("URL:", url)
    print("Status Code:", response.status_code)

    if response.status_code == 200:
        print("Page is working")

    elif response.status_code == 301:
        print("Permanent Redirect")

    elif response.status_code == 302:
        print("Temporary Redirect")

    elif response.status_code == 404:
        print("Page Not Found")

    elif response.status_code == 410:
        print("Page Gone")

    elif response.status_code == 500:
        print("Server Error")

except requests.exceptions.RequestException as e:
    print("Error:", e)