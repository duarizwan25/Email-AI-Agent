from fastapi import APIRouter
from pydantic import BaseModel
from transformers import pipeline

generation_pipeline = pipeline("text-generation", model="gpt2")

router = APIRouter(prefix="/generate", tags=["Text Generation"])

class GenerationRequest(BaseModel):
    prompt: str
    max_length: int = 50

@router.post("/")
def generate_text(request: GenerationRequest):
    result = generation_pipeline(request.prompt, max_length=request.max_length, num_return_sequences=1)[0]
    return {
        "prompt": request.prompt,
        "generated_text": result["generated_text"]
    }
