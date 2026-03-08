import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://realpython.github.io/fake-jobs/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

jobs = soup.find_all("div", class_="card-content")

data = []

for job in jobs:
    title = job.find("h2", class_="title").text.strip()
    company = job.find("h3", class_="company").text.strip()
    location = job.find("p", class_="location").text.strip()

    data.append({
        "Title": title,
        "Company": company,
        "Location": location
    })

df = pd.DataFrame(data)

df.to_csv("jobs.csv", index=False)

print("Jobs scraped successfully!")