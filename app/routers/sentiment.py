from fastapi import APIRouter
from pydantic import BaseModel
from transformers import pipeline

sentiment_pipeline = pipeline("sentiment-analysis")

router = APIRouter(prefix="/sentiment", tags=["Sentiment"])

class SentimentRequest(BaseModel):
    text: str

@router.post("/")
def analyze_sentiment(request: SentimentRequest):
    result = sentiment_pipeline(request.text)[0]
    return {
        "text": request.text,
        "label": result["label"],
        "score": result["score"]
    }
