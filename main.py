from src.agent import ApexAgent
from src.scraper import fetch_tech_news
from deep_translator import GoogleTranslator


def main():
    apex = ApexAgent(name="Apex Alpha")
    translator = GoogleTranslator(source='auto', target='ru')

    print("🔍 Search for news...")
    new_items = fetch_tech_news()

    if not new_items:
        print(f"❌ No news found. Check the internet or URL.")
        return

    new_finds = 0
    for item in new_items:
        if isinstance(apex.memory, dict) and item['link'] not in apex.memory.get('seen_limks', []):
            try:
                translated_text = translator.translate(item['title'])
                print(f"🕒 {item['time']} >> ✨ {translated_text}")
            
            except Exception as e:
                print(f"🕒 {item['time']} >> ✨ {item['title']} (Error translating)")
                
            apex.memory['seen_links'].append(item['link'])
            new_finds += 1

    if new_finds > 0:
        apex.save_memory()
        print(f"✅ Total found {new_finds} new article.")
    else:
        print("There is no new news.")


if __name__ == "__main__":
    main()


    

