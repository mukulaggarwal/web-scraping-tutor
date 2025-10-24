import requests
from bs4 import BeautifulSoup
import csv

BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"


def fetch_books(n_pages=2):
    results = []
    for page in range(1, n_pages+1):
        url = BASE_URL.format(page)
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        for book in soup.select('article.product_pod'):
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text.strip()
            availability = book.find('p', class_='instock availability').text.strip()
            rating = book.find('p', class_='star-rating')['class'][1]
            results.append({'title': title, 'price': price, 'availability': availability, 'rating': rating})
    return results


def main():
    books = fetch_books(n_pages=2)
    with open('books_scraped.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['title', 'price', 'availability', 'rating'])
        writer.writeheader()
        for row in books:
            writer.writerow(row)
    print(f"Scraped {len(books)} books to books_scraped.csv")


if __name__ == "__main__":
    main()
