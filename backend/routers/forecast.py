from fastapi import APIRouter

router = APIRouter(prefix="/forecasting", tags=["Forecasting"])

@router.get("/", summary="Get the forecast")
def get_forecast():
    '''Returns the forecast data.'''
    return {"forecast": [100, 110, 120]}

@router.post("/train", summary="Train the forecasting model")
def train_forecast():
    '''Starts training the forecasting model.'''
    return {"message": "Forecasting model training started!"}
