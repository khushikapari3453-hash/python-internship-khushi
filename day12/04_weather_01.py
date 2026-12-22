
import sys
sys.path.append(r"D:\PythonPackages")

import requests
import json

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

        # Save response to JSON file
        with open(r"D:\INTERNSHIP\python-internship-khushi\day12\weather_data.json", "w") as file:
            json.dump(data, file, indent=4)

        print("\nData saved successfully!")

    else:
        print("API request failed!")
        print("Status Code:", response.status_code)

except requests.exceptions.ConnectionError:
    print("Connection Error! Check your internet connection.")

except requests.exceptions.Timeout:
    print("Request timed out!")

except requests.exceptions.RequestException as e:
    print("Request Error:", e)

except (OSError, TypeError, ValueError) as e:
    print("File or JSON Error:", e)
