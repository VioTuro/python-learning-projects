import requests
from bs4 import BeautifulSoup
from datetime import datetime

def scrape_headlines():
    r = requests.get("https://www.bbc.com/news")
    if int(r.status_code) == 200:
        with open("output/response.html", 'w', encoding='utf-8') as file:
            file.write(r.text)
        with open("output/response.html", 'r', encoding='utf-8') as file:
            soup = BeautifulSoup(file, 'html.parser')
        with open("output/soup_pretty.txt", 'w', encoding='utf-8') as file:
            file.write(soup.prettify())
        headlines = [h2.string for h2 in soup.find_all('h2')]
        for index, headline in enumerate(headlines):
            if headlines.count(headline) > 1 and index > headlines.index(headline):
                continue
            else:
                print(headline)
    else:
        print("Parsing error!")

if __name__ == "__main__":
    scrape_headlines()