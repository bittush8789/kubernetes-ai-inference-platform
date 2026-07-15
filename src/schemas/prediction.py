from pydantic import BaseModel, Field
from typing import List

class LoanPredictionRequest(BaseModel):
    income: float = Field(..., description="Annual income of the applicant", example=55000.0)
    credit_score: float = Field(..., description="Credit score of the applicant", example=720.0)
    loan_amount: float = Field(..., description="Requested loan amount", example=10000.0)

class LoanPredictionResponse(BaseModel):
    approved: bool = Field(..., description="Whether the loan is approved")
    probability: float = Field(..., description="Probability of approval")
    model_version: str = Field(..., description="Model version used for inference")

class ModelInfo(BaseModel):
    model_type: str
    version: str
    features: List[str]
    target: str
    accuracy: float
