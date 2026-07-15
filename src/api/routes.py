from fastapi import APIRouter, HTTPException, Depends
from src.schemas.prediction import LoanPredictionRequest, LoanPredictionResponse, ModelInfo
from src.services.model_service import ModelService
from src.utils.logger import logger
from src.utils.metrics import PREDICTION_COUNT

router = APIRouter()

# Dependency for model service
def get_model_service():
    service = ModelService()
    if not service.is_ready():
        raise HTTPException(status_code=503, detail="Model is not ready")
    return service

@router.get("/health", tags=["System"])
async def health_check():
    return {"status": "ok"}

@router.get("/ready", tags=["System"])
async def ready_check(service: ModelService = Depends(get_model_service)):
    return {"status": "ready"}

@router.get("/model-info", response_model=ModelInfo, tags=["Model"])
async def get_model_info(service: ModelService = Depends(get_model_service)):
    return service.get_metadata()

@router.post("/predict", response_model=LoanPredictionResponse, tags=["Inference"])
async def predict(request: LoanPredictionRequest, service: ModelService = Depends(get_model_service)):
    logger.info(f"Received prediction request: {request.model_dump()}")
    try:
        prediction = service.predict(request)
        PREDICTION_COUNT.labels(model_version=service.get_metadata().get("version", "unknown")).inc()
        return prediction
    except Exception as e:
        logger.error(f"Prediction failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal inference error")
