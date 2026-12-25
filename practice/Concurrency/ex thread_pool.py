#1. Time sequential vs threaded and log the speedup in daily-log.md.
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests
urls = [f"https://jsonplaceholder.typicode.com/posts/{i}" for i in range(1, 21)]
def ft(url):
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    return url, r.json()["title"]
# Sequential
start = time.perf_counter()
for u in urls:
    ft(u)
seq_time = time.perf_counter() - start
print(f"Sequential: {seq_time:.2f}s")
# Threaded
start = time.perf_counter()
with ThreadPoolExecutor(max_workers=8) as ex:
    fut = [ex.submit(ft, u) for u in urls]
    for f in as_completed(fut):
        try:
            url, title = f.result()
        except Exception as err:
            print("Failed:", err)
thr_time = time.perf_counter() - start
speedup = seq_time / thr_time
print(f"Threaded:   {thr_time:.2f}s ({speedup:.2f}x faster)")

#2: Download 10 image URLs concurrently into an images/ folder.
import requests
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
urls=[f"https://picsum.photos/seed/{i}/600/400" for i in range(1, 11)]
d=Path(__file__).parent/ "images"
d.mkdir(exist_ok=True)
def download_image(i,url):
    r=requests.get(url,timeout=10)
    r.raise_for_status()
    path=d/f"img_{i}.jpg"
    path.write_bytes(r.content)
    return path
with ThreadPoolExecutor(max_workers=5) as ex:
    fut=[ex.submit(download_image,i,url) for i,url in enumerate(urls,start=1)]
    for f in as_completed(fut):
        print("Saved:",f.result())

#3.Add error handling so one bad URL doesn't kill the batch.
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import requests
IMAGE_URLS = [
    f"https://picsum.photos/seed/{i}/600/400" for i in range(1, 11)
] + ["https://picsum.photos/this-does-not-exist-404"]  # intentional bad URL
OUT_DIR = Path(__file__).parent / "images"
OUT_DIR.mkdir(exist_ok=True)
def download_image(index, url):
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    file_path = OUT_DIR / f"img_{index}.jpg"
    file_path.write_bytes(r.content)
    return file_path.name
with ThreadPoolExecutor(max_workers=5) as ex:
    futures = {
        ex.submit(download_image, i, url): i
        for i, url in enumerate(IMAGE_URLS, start=1)
    }
    for f in as_completed(futures):
        idx = futures[f]
        try:
            print(f"OK [{idx}]: {f.result()}")
        except Exception as err:
            print(f"FAIL [{idx}]: {err}")