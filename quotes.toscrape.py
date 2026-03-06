import requests
from bs4 import BeautifulSoup

import sys
sys.stdout.reconfigure(encoding='utf-8')

url = "https://quotes.toscrape.com/"

response = requests.get(url, timeout=20)
soup = BeautifulSoup(response.text, "html.parser")

for quote in soup.find_all("div", class_="quote"):
    text = quote.find("span", class_="text").text
    author = quote.find("small", class_="author").text
    tags = quote.find("div", class_="tags").find_all("a", class_="tag")

    print("Frase:", text)
    print("Autor:", author)
    print("Tags:", [tag.text for tag in tags])
    print("------")
