# fetch_all_pages.py: Pull every page of a paginated API, with a timeout and retries on 429/5xx.
import time, requests

URL = "https://dummyjson.com/products"  # free public test API, no key needed
session = requests.Session()

def get_page(skip: int, limit: int = 30, tries: int = 4) -> dict:
    for attempt in range(tries):
        r = session.get(URL, params={"skip": skip, "limit": limit}, timeout=10)
        if r.status_code in (429, 500, 502, 503, 504):
            wait = 2 ** attempt
            print(f"got {r.status_code}, retrying in {wait}s")
            time.sleep(wait)
            continue
        r.raise_for_status()
        return r.json()
    raise RuntimeError("API kept failing")

products, skip = [], 0
while True:
    page = get_page(skip)
    products += page["products"]
    skip += len(page["products"])
    if not page["products"] or skip >= page["total"]:
        break
print(f"fetched {len(products)} products in {skip // 30 + 1} pages")
