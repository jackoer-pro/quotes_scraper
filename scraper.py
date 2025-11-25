import requests
from bs4 import BeautifulSoup
def scraper_quote():
    data=[]
    for page in range(1,6):
        url=f"https://quotes.toscrape.com/page/{page}/"
        response=requests.get(url,timeout=5)
        soup=BeautifulSoup(response.text,"html.parser")
        quotes=soup.find_all("div",class_="quote")
        for q in quotes:
            quote=q.find("span",class_="text").get_text(strip=True)
            author=q.find("small",class_="author").get_text(strip=True)
            data.append({"quote":quote,"author":author} )
    return data
if __name__ == "__main__":
    quotes = scraper_quote()

    for i, item in enumerate(quotes[:10], start=1):
        print(f"{i}. {item['quote']} — {item['author']}")
    
