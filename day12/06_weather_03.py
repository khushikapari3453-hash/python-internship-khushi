
import json
from api_utils import fetch_json

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 22.3039,
    "longitude": 70.8022,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
}

data = fetch_json(url, params)

if data is not None:

    weather = data["current"]

    print("===== RAJKOT WEATHER REPORT =====")
    print("Temperature:", weather["temperature_2m"], "°C")
    print("Humidity:", weather["relative_humidity_2m"], "%")
    print("Wind Speed:", weather["wind_speed_10m"], "km/h")

    with open(
        r"D:\INTERNSHIP\python-internship-khushi\day12\weather_data.json",
        "w"
    ) as file:
        json.dump(data, file, indent=4)

    print("JSON file saved successfully!")
