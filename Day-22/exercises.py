# Day 22 Exercises

import json
import requests
from bs4 import BeautifulSoup

url = 'https://www.bu.edu/president/boston-university-facts-stats/'
response = requests.get(url)
content = response.content
soup = BeautifulSoup(content, 'html.parser')
main = soup.find("main") or soup

data = {}
for item in main.find_all("li"):
    heading = item.find_previous(["h2", "h3", "h4", "h5"])
    title = heading.get_text(strip=True) if heading else "Other"
    text = item.get_text(" ", strip=True)

    if title not in data:
        data[title] = []
    data[title].append(text)

with open("./Day-22/bu_facts.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

url = 'https://archive.ics.uci.edu/dataset/53/iris'
response = requests.get(url)
response.raise_for_status()
content = response.content
soup = BeautifulSoup(content, 'html.parser')

heading = soup.find(string="Variables Table")
table = heading.find_next("table")
rows = table.find_all("tr")
headers = [cell.get_text(strip=True) for cell in rows[0].find_all(["th", "td"])]

variables = []
for row in rows[1:]:
    values = [cell.get_text(strip=True) for cell in row.find_all(["th", "td"])]
    variables.append(dict(zip(headers, values)))

data = {"variables": variables}

with open("./Day-22/iris.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)