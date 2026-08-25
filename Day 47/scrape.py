import requests
from bs4 import BeautifulSoup

URL = 'https://www.amazon.in/Lenovo-13700HX-5050-8GB-Windows-83JE00U7IN/dp/B0FLDRBZC6/ref=sr_1_7?sr=8-7'

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/138.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9"
}

class Scraper:
    def __init__(self):
        self.url = URL

    def scrape(self):
        response = requests.get(self.url, headers=headers)
        product_page = BeautifulSoup(response.content, "html.parser")
        # print(product_page)
        price = product_page.select("span.a-price-whole")[0].getText().strip(".").replace(",", "")
        return [float(price), self.url]
