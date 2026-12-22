
from api_utils import fetch_json

url = "https://jsonplaceholder.typicode.com/posts"

data = fetch_json(url)#fetch_json function

if data is not None:

    print("===== FIRST 5 POST TITLES =====")

    for post in data[:5]:
        print("Title:", post["title"])
