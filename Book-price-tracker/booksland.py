import requests
import json
from bs4 import BeautifulSoup
import mysql.connector
def scrape_site2():

    conn = mysql.connector.connect(host="localhost", Database="bookscraper", user="root" ,password="")
    cur = conn.cursor()

    headers = {
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json"
        }
    limit = 12
    page = 1
    total_books = 0

    while True:
        url = f"https://api.bookslandnepal.com/products?active=true&page={page}&limit={limit}"

        response = requests.get(url, headers=headers)
        data = response.json()
        print(response.status_code)
        books = data.get("data", [])
        meta = data.get("meta", {})
        total = meta.get("total", 0)
        print(f"Page {page}: Fetched {len(books)} books")

        for book in books:

            title = book.get("name", "Unknown Title")
            print(title)
            price_str = book.get("price", "0")
            price = float(price_str)
            print(price)
            stock = book.get("stock_quantity", 0)
            if stock < 0:
                stock = "undefine"
            print(stock)
            slug = book.get("slug", "")
            product_url = "https://bookslandnepal.com/product/" + slug
            print(product_url)
            image_path = book.get("image")

            if image_path:
                image_url = "https://api.bookslandnepal.com" + image_path
            else:
                image_url = ""

            print(image_url)
            source = "bookslandnepal.com"
            total_books += 1
            sql = "INSERT INTO books( bname,price,availability, source, url,image) VALUES(%s,%s,%s,%s,%s,%s)"
            val = (title, price, stock, source, product_url, image_url)
            conn.commit()
            cur.execute(sql, val)

        if not books or (page * limit >= total):
            print("stop pagination")
            break
        page += 1
        cur.close()
        conn.close()
    print("Total books extracted:", total_books)
if __name__ == "__main__":
    scrape_site2()

