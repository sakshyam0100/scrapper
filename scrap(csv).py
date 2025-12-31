import requests
from bs4 import BeautifulSoup
import csv

url = "https://books.toscrape.com/"

def scrap_books(url):
    response = requests.get(url)
    if response.status_code != 200:
        return []

    response.encoding = response.apparent_encoding
    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    all_books = []
    for book in books:
        title = book.h3.a['title']
        price_text = book.find("p", class_="price_color").text

        currency = price_text[0]
        price = float(price_text[1:])

        all_books.append({
            "title": title,
            "currency": currency,
            "price": price
        })

    return all_books


all_books = scrap_books(url)

# 🔹 Write to CSV
with open("books.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["title", "currency", "price"])
    writer.writeheader()
    writer.writerows(all_books)

print("books.csv created successfully!")
