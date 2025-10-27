from transformers import pipeline

# Load Hugging Face pre-trained sentiment analysis model
sentiment_pipeline = pipeline("sentiment-analysis")

def analyze_sentiment(text: str):
    result = sentiment_pipeline(text)[0]
    return {"label": result['label'], "score": float(result['score'])}
