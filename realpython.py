import requests
from bs4 import BeautifulSoup
import sys

sys.stdout.reconfigure(encoding="utf-8")

url = "https://realpython.github.io/fake-jobs/"

response = requests.get(url, timeout=20)
soup = BeautifulSoup(response.text, "html.parser")

for job in soup.find_all("div", class_="card-content"):
    title = job.find("h2", class_="title is-5").text.strip()
    subtitle = job.find("h3", class_="subtitle is-6 company").text.strip()
    company = job.find("h3", class_="company").text.strip()
    location = job.find("p", class_="location").text.strip()
    date = job.find("time").text.strip()

    print("Vaga:", title)
    print("Subtítulo:", subtitle)
    print("Empresa:", company)
    print("Local:", location)
    print("Data:", date)
    print("-----------")