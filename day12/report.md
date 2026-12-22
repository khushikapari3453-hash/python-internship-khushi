# Day 12 – APIs and Requests Library

## 1. Topics Covered

- Introduction to API
- REST API and Endpoints
- GET and POST methods
- Query Parameters
- HTTP Headers
- HTTP Status Codes
- Python Requests Library
- Fetching API Data
- JSON Responses
- Nested JSON Data
- API Rate Limits
- API Keys
- Error Handling
- Saving API Responses to JSON Files
- Creating and Reusing Python Modules

## 2. What is an API?

API stands for **Application Programming Interface**.

It allows two software applications to communicate and exchange data.

Example: A weather application uses an API to get weather information.

## 3. HTTP Methods

- **GET:** Retrieves data from a server.
- **POST:** Sends data to a server.

## 4. HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK – Request successful |
| 301 | Moved Permanently |
| 400 | Bad Request |
| 401 | Unauthorized |
| 404 | Not Found |
| 429 | Too Many Requests |
| 500 | Internal Server Error |

## 5. Requests Library

The Requests library is used to send HTTP requests in Python.

Installation:

```bash
python -m pip install requests
```

Example:

```python
import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url, timeout=10)

if response.status_code == 200:
    data = response.json()
    print(data)
```

## 6. Query Parameters

Query parameters are used to send additional information to an API.

Example:

```python
params = {
    "id": 1
}

response = requests.get(url, params=params, timeout=10)
```

## 7. JSON Data

JSON stands for JavaScript Object Notation.

It is a format used to store and exchange data between applications.

We use:

```python
data = response.json()
```

to convert an API JSON response into Python data.

## 8. Practical Work

### Practical 1: Fetch First 5 Post Titles

Used JSONPlaceholder API to retrieve posts and print the first five titles.

### Practical 2: Currency Exchange API

Used ExchangeRate API to retrieve USD to INR exchange rate.

Displayed:
- Base Currency
- Target Currency
- Exchange Rate

### Practical 3: Weather API

Used Open-Meteo API to retrieve Rajkot weather information.

Displayed:
- Temperature
- Humidity
- Wind Speed

### Practical 4: Error Handling

Handled:
- ConnectionError
- Timeout
- RequestException
- Non-200 status codes

### Practical 5: Save API Response to JSON File

Used `json.dump()` to save the API response into `weather_data.json`.

Example:

```python
with open("weather_data.json", "w") as file:
    json.dump(data, file, indent=4)
```

### Practical 6: Reusable API Function

Created `api_utils.py` containing a reusable function:

```python
def fetch_json(url, params=None):
    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        if response.status_code == 200:
            return response.json()
        else:
            print("API request failed!")
            return None

    except requests.exceptions.RequestException as e:
        print("Error:", e)
        return None
```

Reused this function in both Posts API and Weather API programs.

## 9. Important Questions

**Q1. What does status code 404 mean?**

404 means Not Found. The requested resource does not exist on the server.

**Q2. Why set a timeout?**

A timeout sets the maximum waiting time for an API response.

**Q3. What is the difference between GET and POST?**

GET retrieves data from a server, whereas POST sends data to a server.

**Q4. How do you pass query parameters?**

We pass query parameters using the `params` argument in the requests.get() method.
