# python -m pip install requests
# => get data from web (html,json,xml)
# python -m pip install beautifulsoup4
# => parse html data 
# 
# first time
# install git
# git config --global user.name"sakshyam0100"
# git config --global user.email"baskotaji01@gmail.com" 
#create repository in github
#copy paste git code from github in cmd
#
#Always
# git add .
# git commit -m "your message"
#####
# 1. change the code
# 2. git add .
# 3. git commit -m "your message"
# 4. git push

import requests 
from bs4 import BeautifulSoup 
url="https://books.toscrape.com/"
def scrap_books(url):
    response=requests.get(url)
    if response.status_code != 200:
        return
    response.encoding = response.apparent_encoding
    soup = BeautifulSoup(response.text,"html.parser")
    books = soup.find_all("article",class_="product_pod")
    all_books=[]
    for book in books:
        title=book.h3.a['title']
       
        price=book.find("p", class_="price_color").text
        currency=price[0]
        price=float(price[1::])
        book={
            "title":title,
            "currency":currency,
            "price":price,
            
        }
        all_books.append(book)
    return all_books

all_books = scrap_books(url)
with open('books.json','w', encoding="utf-8") as f:
    import json
    json.dump(all_books,f,ensure_ascii=False,indent=2)