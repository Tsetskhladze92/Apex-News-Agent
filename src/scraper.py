import requests
from bs4 import BeautifulSoup


def fetch_tech_news():
    url = "https://news.ycombinator.com/newest"
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')

        articles = []
        rows = soup.select('.athing')
        subtexts = soup.select('.subline')

        for i in range(len(rows[:15])):
            title_tag = rows[i].select_one('.titleline > a')
            time_tag = subtexts[i].select_one('.age') if i < len(subtexts) else None

            if title_tag and time_tag:
                time_text = time_tag.get_text()

            if "day" not in time_text:
                articles.append({
                "title": title_tag.get_text(),
                "link": title_tag['href'],
                "time": time_text
            })
        return articles
    except Exception as e:
        print(f"❌ Scraping error: {e}")
        return []