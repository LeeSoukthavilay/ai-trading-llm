
from fastapi import APIRouter, HTTPException
from app.services.data_loader import data_loader

router = APIRouter()

@router.get("/historical")
def get_historical_data(symbol: str = "GC=F", period: str = "2y"):
    # Convert period to start/end dates logic if needed, 
    # for now defaulting to data_loader defaults
    data = data_loader.fetch_data()
    if data.empty:
        raise HTTPException(status_code=404, detail="Data not found")
    
    # Return as records
    return {
        "symbol": symbol,
        "data": data.reset_index().to_dict(orient="records")
    }
