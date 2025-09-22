import requests
import pandas as pd
from bs4 import BeautifulSoup

def get_html(url: str) -> str:
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.text

def parse_news(html: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    ul = soup.find("ul", class_="headline--popular__list")
    if not ul:
        print("Daftar berita tidak ditemukan.")
        return []
    articles = ul.find_all("li", class_="headline--popular__list__item")

    news = []
    for article in articles:
        a_tag = article.find("a")
        url = a_tag.get("href") if a_tag else ""
        title_tag = article.find("span", class_="headline__item__title")
        title = title_tag.text.strip() if title_tag else ""
        news.append({
            "Title": title,
            "Link": url
        })
    return news

def parse_detailed_news(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")
    boxs = soup.find_all("div", class_="read-page-box__author")
    for box in boxs:
        writer = box.find("a", class_="read-page-box__author__name") if box else None
        author = writer.text.strip() if writer else ""
        update = box.find("span", class_="read-page-box__author__updated") if box else None
        updated = update.text.strip() if update else ""
        content_div = soup.find("div", class_="article-content-body__item-content")
        paragraphs = content_div.find_all("p") if content_div else []
        content = "\n".join(p.text.strip() for p in paragraphs)
    return {
        "Author": author,
        "Updated": updated,
        "Content": content
    }

if __name__ == "__main__":
    url = "https://www.liputan6.com/"
    html = get_html(url)
    news = parse_news(html)

    for item in news:
        print(f"Title: {item['Title']}")
        print(f"Link: {item['Link']}")
        if item['Link']:
            detail_html = get_html(item['Link'])
            detail = parse_detailed_news(detail_html)
            print(f"Author: {detail['Author']}")
            print(f"Updated: {detail['Updated']}")
            print(f"Content: {detail['Content']}\n{'-'*60}\n")
            # Tambahkan detail ke item
            item['Author'] = detail['Author']
            item['Updated'] = detail['Updated']
            item['Content'] = detail['Content']
        else:
            print("Detail tidak tersedia.\n" + "-"*60 + "\n")
            item['Author'] = ""
            item['Updated'] = ""
            item['Content'] = ""

    df = pd.DataFrame(news)
    df.to_excel("Liputan6_News.xlsx", index=False)
    print("Data saved to Liputan6_News.xlsx")