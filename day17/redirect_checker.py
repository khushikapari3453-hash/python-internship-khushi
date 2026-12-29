import sys
sys.path.append(r"D:\PythonPackages")

import requests

url = input("Enter website URL: ")

try:

    response = requests.get(
        url,
        allow_redirects=True,
        timeout=10
    )

    print("\nFinal URL:", response.url)

    print("Final Status:", response.status_code)

    print("\nRedirect Chain:")

    if response.history:

        for redirect in response.history:

            print(
                redirect.status_code,
                "->",
                redirect.url
            )

    else:

        print("No redirects found")

except requests.exceptions.RequestException as e:

    print("Error:", e)
