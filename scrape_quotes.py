import requests
from bs4 import BeautifulSoup
import csv
import time
import random

# Website base URL
BASE = "https://quotes.toscrape.com/page/{page}/"

# CSV file to save data
csv_file = "quotes.csv"

# List to hold rows
rows = []

# Start with page 1
page = 1

while True:
    url = BASE.format(page=page)
    print(f"Scraping {url} ...")

    # Step 1: Download HTML of the page
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})

    # If page not found, stop
    if response.status_code != 200:
        break

    # Step 2: Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 3: Find all quote blocks
    quotes = soup.find_all("div", class_="quote")

    if not quotes:
        break  # stop if no more quotes

    # Step 4: Extract data from each quote block
    for q in quotes:
        text = q.find("span", class_="text").get_text(strip=True)
        author = q.find("small", class_="author").get_text(strip=True)
        tags = [t.get_text() for t in q.find_all("a", class_="tag")]

        rows.append([text, author, ", ".join(tags)])

    # Step 5: Go to next page
    page += 1

    # Add random delay to avoid hammering server
    time.sleep(random.uniform(1, 2))

# Step 6: Save to CSV
with open(csv_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Quote", "Author", "Tags"])
    writer.writerows(rows)

print(f"✅ Done! Saved {len(rows)} quotes into {csv_file}")
