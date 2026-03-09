# 🚀 Apex Alpha: AI News Agent

**Apex Alpha** is an  intelligent Python-based news Aggregator designed to monitor, filter and translate the latest technology trends in real-time.

## ✨ Key Features
* **Automated Scraping**: Periodically fetches top stories fromHacker News (Y combinator).
* **Smart Time Filtering**: Intelligently filters articles to show only the most recent news (posted within the last 24 hours).
* **Multi-Language Support**: Seamlessly sranslates headlines using the 'deep-translator' library.
* **Persistence Layer**: User a JSON-based memory system to track "seen" articles and prevent duplicates.
* **Containerized Environment**: Includes a 'Dockerfile' for easy deployment across any infrastructure.


## 🛠️ Technology Stack
* **Language**: Python 3.13
* **Libraries**: BeautfulSoup4, Requests, Deep-Translator
* **DevOps**: Docker, Git

## 🚀 Getting Started 

### Prerequisites
* Python 3.10+ installed
* Docker (optional for containerized run)

### Installation
1. **Clone the repository:**
   '''bash
   git clone [https://github.com/Tsetskhladze92/Apex_Agent.git](https://github.com/Tsetskhladze92/Apex_Agent.git) cd Apex_Agent
   '''
2. **Setup Virtual Environment:**
   '''bash
   python -m venv venv
   source venv\bin\activate # on Windows: venv\Scripts\activate
   '''
3. **Install Dependencies:**
   '''bash
   pip install -r requirements.txt
   '''

### Running the Agent
Simply run the main entry point:
'''bash
python main.py
