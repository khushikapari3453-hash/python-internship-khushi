import sys
sys.path.append(r"D:\PythonPackages")

import requests

url = "https://open.er-api.com/v6/latest/USD"

params={"base":"USD"}

try:
    response=requests.get(url,params=params,timeout=10)

    if response.status_code==200:
        data=response.json()

        print("===== CURRENCY EXCHANGE RATE =====")
        print("base currancy:",data["base_code"])
        print("target currncy INR:")
        print("exchange rate:",data["rates"]["INR"])

    else:
        print("api request faild")

except requests.exceptions.RequestException as e:
    print("error:",e)