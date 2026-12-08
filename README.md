
# Web Scraper for Quotes

## Project Description
This project is a Python-based web scraper that collects quotes, authors, and tags from a public website using Requests and BeautifulSoup.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON

## Features
- Extracts quotes and author names.
- Collects tags for each quote.
- Handles HTTP request errors.
- Saves extracted data into a JSON file.
- Collects up to 20 quotes.

## Website Used
https://quotes.toscrape.com/

## Why This Source?
Quotes to Scrape is a public practice website designed for learning web scraping. It does not require login, and this project collects only publicly displayed quotes and author names.

## How to Run
Install the required libraries:

```bash
py -m pip install requests beautifulsoup4
```

Run the program:

```bash
py web_scraper.py
```

## Output
The extracted data is saved in `quotes.json`.
