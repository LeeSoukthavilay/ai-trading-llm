
from fastapi import APIRouter
from app.services.scraper import scraper_service

router = APIRouter()

@router.get("/sentiment")
def get_news_sentiment():
    news = scraper_service.get_financial_news()
    return {"news": news}
