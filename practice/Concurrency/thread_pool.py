import time
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
URLS = [f"https://jsonplaceholder.typicode.com/posts/{i}" for i in range(1, 21)]
def fetch(url):
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    return url, r.json()["title"]
# Sequential baseline
start = time.perf_counter()
for u in URLS:
    fetch(u)
print(f"Sequential: {time.perf_counter() - start:.2f}s")
# Threaded
start = time.perf_counter()
with ThreadPoolExecutor(max_workers=8) as ex:
    futures = [ex.submit(fetch, u) for u in URLS]
    for f in as_completed(futures):
        try:
            url, title = f.result()
        except Exception as e:
            print("Failed:", e)
print(f"Threaded: {time.perf_counter() - start:.2f}s")
# Simpler: map keeps input order
with ThreadPoolExecutor(max_workers=8) as ex:
    results = list(ex.map(fetch, URLS))