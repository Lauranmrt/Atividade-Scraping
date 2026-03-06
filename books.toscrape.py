import requests
from bs4 import BeautifulSoup

import sys
sys.stdout.reconfigure(encoding='utf-8')

url = "https://books.toscrape.com/"

response = requests.get(url, timeout=20)
soup = BeautifulSoup(response.text, "html.parser")

for book in soup.find_all("article", class_="product_pod"):
    price = book.find("p", class_="price_color")
    rating = book.find("p", class_="star-rating")
    title = book.find("h3").find("a")["title"]
    instock = book.find("p", class_="instock availability").text.strip()

    print("Preço:", price.text)
    print("Rating:", rating["class"][1])
    print("Título:", title)
    print("Disponível:", instock)
    print("---------")
