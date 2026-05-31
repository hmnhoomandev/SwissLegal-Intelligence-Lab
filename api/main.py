from fastapi import FastAPI
from pydantic import BaseModel
from src.config import OPENAI_API_KEY

app = FastAPI(title="SwissLegal Intelligence Lab API")


class InferenceRequest(BaseModel):
    text: str


@app.get("/")
def read_root():
    return {"message": "SwissLegal Intelligence Lab API is ready."}


@app.post("/assistant-summary")
def assistant_summary(request: InferenceRequest):
    if not OPENAI_API_KEY:
        return {"error": "OPENAI_API_KEY is not configured. Please set it in .env."}

    return {
        "text": request.text,
        "summary": "This API stub is ready for a future OpenAI-based assistant.",
    }
