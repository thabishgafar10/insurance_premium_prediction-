from pydantic import BaseModel,Field
from typing import Dict

class PredictionResponse(BaseModel):
    predicted_category: str = Field(..., description="The predicted insurance premium category",example="high")

    confidence: float = Field(..., description="Model's confidence score for the predicted class (range: 0 to 1)",example=0.85)

    class_probabilities: Dict[str, float] = Field(..., description="Probability distribution accross all possible classes",example={"low": 0.05, "medium": 0.10, "high": 0.85})
 