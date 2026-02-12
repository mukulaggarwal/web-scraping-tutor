import requests
from bs4 import BeautifulSoup
import csv
import argparse

BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"


def fetch_books(n_pages=2, max_books=None):
    """Fetch books from books.toscrape.com with optional limit.
    
    Args:
        n_pages (int): Number of pages to scrape
        max_books (int): Maximum number of books to fetch (None for no limit)
    
    Returns:
        list: List of book dictionaries
    """
    results = []
    books_fetched = 0
    
    for page in range(1, n_pages+1):
        if max_books and books_fetched >= max_books:
            break
            
        url = BASE_URL.format(page)
        try:
            response = requests.get(url)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            for book in soup.select('article.product_pod'):
                if max_books and books_fetched >= max_books:
                    break
                    
                title = book.h3.a['title']
                price = book.find('p', class_='price_color').text.strip()
                availability = book.find('p', class_='instock availability').text.strip()
                rating = book.find('p', class_='star-rating')['class'][1]
                
                results.append({
                    'title': title, 
                    'price': price, 
                    'availability': availability, 
                    'rating': rating
                })
                books_fetched += 1
                
        except requests.RequestException as e:
            print(f"Error fetching page {page}: {e}")
            continue
            
    return results


def main():
    parser = argparse.ArgumentParser(description='Scrape books from books.toscrape.com')
    parser.add_argument('--pages', type=int, default=2, help='Number of pages to scrape (default: 2)')
    parser.add_argument('--max-books', type=int, default=10, help='Maximum number of books to fetch (default: 10)')
    parser.add_argument('--output', type=str, default='books_scraped.csv', help='Output CSV file (default: books_scraped.csv)')
    
    args = parser.parse_args()
    
    print(f"Scraping up to {args.max_books} books from {args.pages} pages...")
    books = fetch_books(n_pages=args.pages, max_books=args.max_books)
    
    with open(args.output, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['title', 'price', 'availability', 'rating'])
        writer.writeheader()
        for row in books:
            writer.writerow(row)
    
    print(f"Successfully scraped {len(books)} books to {args.output}")


if __name__ == "__main__":
    main()
