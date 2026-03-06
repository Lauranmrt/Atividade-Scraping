import requests
from bs4 import BeautifulSoup
import sys

sys.stdout.reconfigure(encoding="utf-8")

url = "https://github.com/trending"

response = requests.get(url, timeout=20)
soup = BeautifulSoup(response.text, "html.parser")

for repo in soup.find_all("article", class_="Box-row"):
    title = repo.find("h2").text.strip()
    description = repo.find("p").text.strip()
    
    language_tag = repo.find("span", itemprop="programmingLanguage")
    language = language_tag.text.strip() if language_tag else "N/A"

    stars = repo.find("a", href=lambda x: x and "stargazers" in x).text.strip()
    today = repo.find("span", class_="d-inline-block float-sm-right").text.strip()
    connections = repo.find("a", href=lambda x: x and "forks" in x).text.strip()

    print("Repositório:", title)
    print("Descrição:", description)
    print("Linguagem:", language)
    print("Stars:", stars)
    print("Stars hoje:", today)
    print("Conexões:", connections)
    print("-------------------")
