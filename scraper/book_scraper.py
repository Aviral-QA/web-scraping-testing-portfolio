import requests
from bs4 import BeautifulSoup
import csv

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def scrape_books(pages=2):
    all_books = []

    for page_num in range(1, pages + 1):
        url = BASE_URL.format(page_num)
        response = requests.get(url)
        if response.status_code != 200:
            break  # no more pages

        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.h3.a["title"]
            price_text = book.find("p", class_="price_color").text
            price = float(price_text.replace("£", "").strip())
            availability = book.find("p", class_="instock availability").text.strip()
            rating_class = book.find("p", class_="star-rating")["class"]
            rating_word = [c for c in rating_class if c != "star-rating"][0]
            rating = RATING_MAP.get(rating_word, 0)

            all_books.append({
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating
            })

    return all_books


def save_to_csv(books, filepath="data/books.csv"):
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "price", "availability", "rating"])
        writer.writeheader()
        writer.writerows(books)


if __name__ == "__main__":
    books = scrape_books(pages=2)
    save_to_csv(books)
    print(f"Scraped {len(books)} books and saved to data/books.csv")