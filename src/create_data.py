import requests
import pickle
import os
import time

SEARCH = "stanford"
URL = "https://api.openalex.org/works"
API_KEY = os.getenv("OPENALEX_API_KEY")

headers = {
    "Autorization": f"Bearer {API_KEY}"
}

page = 1
cursor = "*"

all_results = []
max_page = 10

while page <= max_page:
    params = {
        "search": SEARCH,
        # "page": null,
        "per_page": 25,
        "cursor": cursor
    }
    try:
        req = requests.get(URL, params=params, headers=headers)
        req.raise_for_status()

        data = req.json()

        results = data.get("results", [])
        if not results:
            break

        all_results.extend(results)

        page += 1

        cursor = data["meta"].get("next_cursor")
        if not cursor:
            break

    except Exception as e:
        print(f"Error fetching data: {e}")
        break;

    time.sleep(0.1)

with open("data/results.pkl", "wb") as f:
    pickle.dump(all_results, f)
