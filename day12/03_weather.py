
import sys
sys.path.append(r"D:\PythonPackages")

import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 22.3039,
    "longitude": 70.8022,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
}

try:
    response = requests.get(url, params=params, timeout=10)

    if response.status_code == 200:
        data = response.json()

        print("===== RAJKOT WEATHER REPORT =====")

        weather = data["current"]

        print("Temperature:", weather["temperature_2m"], "°C")
        print("Humidity:", weather["relative_humidity_2m"], "%")
        print("Wind Speed:", weather["wind_speed_10m"], "km/h")

    else:
        print("API request failed!")

except requests.exceptions.RequestException as e:
    print("Error:", e)
