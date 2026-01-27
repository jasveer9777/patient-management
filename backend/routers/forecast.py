from fastapi import APIRouter

router = APIRouter(prefix="/forecasting", tags=["Forecasting"])

@router.get("/")
def get_forecast():
    return {"forecast": [100, 110, 120]}

@router.post("/train")
def train_forecast():
    return {"message": "Forecasting model training started!"}
