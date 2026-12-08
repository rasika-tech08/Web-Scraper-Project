
import requests
from bs4 import BeautifulSoup
import json
import time

BASE_URL = "https://quotes.toscrape.com/page/{}/"
quotes_data = []

for page in range(1, 3):
    url = BASE_URL.format(page)

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        quote_blocks = soup.select("div.quote")

        for block in quote_blocks:
            quote = block.select_one("span.text")
            author = block.select_one("small.author")
            tags = block.select("a.tag")

            if quote and author:
                quotes_data.append({
                    "quote": quote.get_text(strip=True),
                    "author": author.get_text(strip=True),
                    "tags": [tag.get_text(strip=True) for tag in tags]
                })

        print(f"Page {page} completed.")

    except requests.RequestException as error:
        print(f"Error on page {page}: {error}")

    if page < 2:
        time.sleep(1)

with open("quotes.json", "w", encoding="utf-8") as file:
    json.dump(quotes_data[:20], file, ensure_ascii=False, indent=4)

print(f"Done! {len(quotes_data[:20])} quotes saved to quotes.json")
