import requests
from collections import Counter
import json
try:
    r=requests.get("https://jsonplaceholder.typicode.com/posts",timeout=10)
    r.raise_for_status()
    posts=r.json()
    print(f"Fetched {len(posts)} posts")
    for post in posts[:5]:
        print(post["title"])
    c = Counter(i["userId"] for i in posts)
    print(dict(c))
    with open("posts.json","w",encoding="utf-8") as f:
        json.dump(dict(c),f,indent=2)
except requests.RequestException as e:
    print("request failed:",e)