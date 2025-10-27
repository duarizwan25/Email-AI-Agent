from fastapi import FastAPI
from app.routers import sentiment, generation

app = FastAPI(
    title="AI API Service",
    description="Advanced AI API with Hugging Face + FastAPI",
    version="1.0.0"
)

app.include_router(sentiment.router)
app.include_router(generation.router)

@app.get("/")
def root():
    return {"message": "Welcome to the AI API Service"}
