
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.endpoints import market, prediction, news

app = FastAPI(title="Gold Price Prediction API")

# Enable CORS for Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, specify the frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(market.router, prefix="/api/market", tags=["Market"])
app.include_router(prediction.router, prefix="/api/prediction", tags=["Prediction"])
app.include_router(news.router, prefix="/api/news", tags=["News"])

@app.get("/")
def read_root():
    return {"message": "Welcome to AI-Laps Gold Prediction API"}
