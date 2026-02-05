
import requests
from bs4 import BeautifulSoup
from textblob import TextBlob
from app.services.data_loader import data_loader

class NewsScraper:
    def get_financial_news(self):
        # Using Yahoo Finance RSS for Gold
        url = "https://finance.yahoo.com/rss/headline?s=GC=F"
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(url, headers=headers, timeout=5)
            soup = BeautifulSoup(response.content, 'xml')
            items = soup.find_all('item')
            
            news_list = []
            for item in items[:5]: # Get top 5 headlines
                title = item.title.text
                link = item.link.text
                pub_date = item.pubDate.text
                
                # Sentiment Analysis
                blob = TextBlob(title)
                sentiment_score = blob.sentiment.polarity
                
                # Default
                sentiment_label = "Neutral"
                direction = "Sideways"

                if sentiment_score > 0.05:
                    sentiment_label = "Positive"
                    direction = "Bullish (Price Up 📈)"
                elif sentiment_score < -0.05:
                    sentiment_label = "Negative"
                    direction = "Bearish (Price Down 📉)"
                
                news_list.append({
                    "title": title,
                    "link": link,
                    "pub_date": pub_date,
                    "sentiment": sentiment_label,
                    "direction": direction,
                    "score": sentiment_score
                })
            return news_list
        except Exception as e:
            print(f"Error fetching news: {e}")
            return []

scraper_service = NewsScraper()
