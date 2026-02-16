'''html_files = response.text
    soup = BeautifulSoup(html_files, "html.parser")
        print(soup.title.text)
        books = soup.find_all("article", class_="product_pod")
        first_book = books[0]'''
'''h3_tag = first_book.find("h3")
a_tag = first_book.find("a")
title = a_tag["title"]
print(title)'''

'''price_text = price_tag.text
price = price_text.replace("", "")
print(price)'''
'''import mysql.connector
conn = mysql.connector.connect(host="localhost",database="bookscraper",user="root",password="")
cur = conn.cursor()
print("connect to DB success!!")
sql = "INSERT INTO books (bname, price, availability, source,url) VALUES (%s, %s, %s,%s,%s)"
val=("dear diary", 35, "out of stock", "bookstoscrape","https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html")
cur.execute(sql,val)
conn.commit()
cur.close()
conn.close()
print("success")'''

import requests

url = "https://api.bookslandnepal.com/products?active=true&page=1&limit=12"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

response = requests.get(url, headers=headers)

print("Status:", response.status_code)
print(response.text[:500])  # first 500 chars only
