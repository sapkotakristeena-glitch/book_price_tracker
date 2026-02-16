import requests
from bs4 import BeautifulSoup
import re
import mysql.connector
conn = mysql.connector.connect(host="localhost", database="bookscraper", user="root", password="")
cursor = conn.cursor()

def scrape_site1():


    base_url = "http://books.toscrape.com/"
    all_books =[]
    Total_page= 50
    for page in range(1, Total_page+1):  # pages 1 to 50

        if page == 1:
            url = base_url
        else:
            url = base_url + "catalogue/page-" + str(page) + ".html"

        print(f"Scraping page {page}...")
        response = requests.get(url)

        if response.status_code != 200:
            print("Failed to fetch page", page)
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        for book_items in books:
            bname = book_items.find("h3").find("a")["title"]
            print(bname)
            price_tag = book_items.find("p", class_="price_color")
            price_text = price_tag.text
            price_number = re.findall(r"[\d.]+", price_text)[0]  # find digits and dot
            price = float(price_number)
            print(price)
            availability_tag = book_items.find("p", class_="instock availability")
            availability = availability_tag.text.strip()
            print(availability)
            partial_find = book_items.find("h3").find("a")["href"]
            partial_url = base_url + partial_find
            print(partial_url)
            book_url = "http://books.toscrape.com/" + partial_url
            image_find = book_items.find("img")["src"]
            image_url = base_url + image_find
            print(image_url)
            sql = "INSERT INTO books( bname,price,availability, source, url,image) VALUES(%s,%s,%s,%s,%s,%s)"
            val = (bname, price, availability, "bookstoscrape", book_url, image_url)
            cursor.execute(sql,val)
            conn.commit()

            book={
                "bname": bname,
                "price": price,
                "availability": availability,
                "source": "bookstoscrape",
                "url": book_url

            }
            all_books.append(book)

    print("Total books:", len(all_books))
    print("All books are stored in MySQL")

if __name__ == "__main__":
    scrape_site1()

def scrape_site2():
    '''conn = mysql.connector.connect(host="localhost", database="bookscraper", user="root", password="")

    cursor = conn.cursor()'''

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
            cursor.execute(sql, val)
            conn.commit()


        if not books or (page * limit >= total):
            print("stop pagination")
            break
        page += 1

    print("Total books extracted:", total_books)
if __name__ == "__main__":
    scrape_site2()
cursor.close()
conn.close()





