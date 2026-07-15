import joblib
import json
import os
import pandas as pd
from src.utils.logger import logger
from src.schemas.prediction import LoanPredictionRequest, LoanPredictionResponse

class ModelService:
    _instance = None
    _model = None
    _scaler = None
    _metadata = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ModelService, cls).__new__(cls)
            cls._instance.load_model()
        return cls._instance

    def load_model(self):
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        model_dir = os.path.join(base_dir, 'model')
        
        try:
            self._model = joblib.load(os.path.join(model_dir, 'model.pkl'))
            self._scaler = joblib.load(os.path.join(model_dir, 'scaler.pkl'))
            with open(os.path.join(model_dir, 'metadata.json'), 'r') as f:
                self._metadata = json.load(f)
            logger.info("Model artifacts loaded successfully.")
        except Exception as e:
            logger.error(f"Failed to load model artifacts: {str(e)}")
            self._model = None

    def is_ready(self) -> bool:
        return self._model is not None and self._scaler is not None

    def get_metadata(self) -> dict:
        return self._metadata or {}

    def predict(self, request: LoanPredictionRequest) -> LoanPredictionResponse:
        df = pd.DataFrame([{
            'income': request.income,
            'credit_score': request.credit_score,
            'loan_amount': request.loan_amount
        }])
        
        scaled_data = self._scaler.transform(df)
        prediction = self._model.predict(scaled_data)[0]
        probabilities = self._model.predict_proba(scaled_data)[0]
        
        approved = bool(prediction == 1)
        prob = float(probabilities[1])
        version = self._metadata.get('version', 'unknown') if self._metadata else 'unknown'
        
        logger.info(f"Prediction made. Approved: {approved}, Probability: {prob}")
        
        return LoanPredictionResponse(
            approved=approved,
            probability=prob,
            model_version=version
        )
