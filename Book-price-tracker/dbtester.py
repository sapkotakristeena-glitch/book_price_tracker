import requests
from bs4 import BeautifulSoup
import re
import mysql.connector

conn = mysql.connector.connect(host="localhost", database="bookscraper", user="root", password="")
cursor = conn.cursor()
url = "https://www.gutenberg.org/ebooks/search/?sort_order=release_date&page=1"
response = requests.get(url)
print("status:", response.status_code)
soup = BeautifulSoup(response.text, "html.parser")
books = soup.find_all("li", class_="booklink" )
first_book = books[0]
title = first_book.find("span", class_="title").text
print("title:", title)
author = first_book.find("span", class_="subtitle").text
print("author:", author)
