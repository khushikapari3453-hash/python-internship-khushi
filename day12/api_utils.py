
import sys
sys.path.append(r"D:\PythonPackages")

import requests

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
            print("Status Code:", response.status_code)
            return None

    except requests.exceptions.ConnectionError:
        print("Connection Error!")
        return None

    except requests.exceptions.Timeout:
        print("Request timed out!")
        return None

    except requests.exceptions.RequestException as e:
        print("Request Error:", e)
        return None

    except ValueError:
        print("Invalid JSON response!")
        return None
