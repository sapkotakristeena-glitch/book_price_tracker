import re

import requests
from bs4 import BeautifulSoup

page=1
while True:
    url = "https://booksmandala.com/best-sellers?page=" + str(page) + "&_rsc=1ynws"
    response = requests.get(url)
    print("status:", response.status_code)
    soup = BeautifulSoup(response.text,"html.parser")
    if "-No more data to load-" in response.text:
        print("No more data to load-")


    end_div = soup.find("div", string="-No More Data To Load-")
    if end_div:
        print("No more data to load-")



    books = soup.find_all("article", class_="book-card")
    print(f"Total books found on {page}:", len(books))
    for book in books:
        title = book.find("div", class_="book-title").text
        print("title:", title)
        author = book.find("span").text
        print("author:", author)
        price_tag = book.find("div", class_="book-price book-card__price").get_text(strip=True)
        price_number = re.findall(r"\d+", price_tag)
        price= float(price_number[0])
        print("price:", price)
        stock_div = book.find("div", class_="book-content__header__stock")
        if stock_div:
            stock_text = stock_div.get_text(strip=True)
        else:
            stock_text = "Not available"

        print("Stock text:", stock_text)

        stock_number = re.findall(r'\d+', stock_text)
        stock = int(stock_number[0]) if stock_number else 0

        print("Stock:", stock)
    page = page + 1