import requests
import csv 
import time
from bs4 import BeautifulSoup
resp = requests.get("https://books.toscrape.com/", timeout=10,
                    headers={"User-Agent": "internship-learning/1.0"})
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")
with open("books.csv","w",newline="",encoding="utf-8") as f:
    wr=csv.writer(f)
    wr.writerow(["title","price"])
    for card in soup.select("article.product_pod"):
        title=card.h3.a["title"]
        price=card.select_one("p.price_color").text
        wr.writerow([title,price])