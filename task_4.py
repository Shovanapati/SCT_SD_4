import requests
from bs4 import BeautifulSoup
import pandas as pd

website = input("Enter website (e.g., books.toscrape.com): ").strip()
pages = int(input("Enter number of pages to scrape: "))
output_file = input("Enter output CSV file name (e.g., products.csv): ").strip()

base_url = f"http://{website}/catalogue/page-{{}}.html"

titles = []
prices = []
ratings = []

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

for page in range(1, pages + 1):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    products = soup.find_all('article', class_='product_pod')

    for product in products:
        title = product.h3.a['title']
        price = product.find('p', class_='price_color').text.strip()
        rating_class = product.find('p', class_='star-rating')['class'][1]
        rating = rating_map.get(rating_class, 0)

        titles.append(title)
        prices.append(price)
        ratings.append(rating)

df = pd.DataFrame({
    'Title': titles,
    'Price': prices,
    'Rating': ratings
})

df.to_csv(output_file, index=False)
print(f"Scraping complete. Data saved to {output_file}")