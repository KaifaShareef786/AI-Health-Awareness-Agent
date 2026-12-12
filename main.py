
import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from orchestrator import HealthOrchestrator

load_dotenv()

app = FastAPI(
    title="HealthMind AI API",
    description="Multi-Agent Public Health Education API",
    version="1.0.0"
)

origins = [
    item.strip()
    for item in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5500,http://127.0.0.1:5500"
    ).split(",")
    if item.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)


class ChatRequest(BaseModel):
    message: str = Field(min_length=2, max_length=2000)
    history: list[dict] = Field(default_factory=list, max_length=10)


@app.get("/")
def home():
    return {
        "project": "HealthMind AI",
        "status": "running",
        "description": "AI Health Awareness Assistant"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/chat")
def chat(request: ChatRequest):

    try:
        orchestrator = HealthOrchestrator()

        result = orchestrator.process(
            message=request.message,
            history=request.history
        )

        return result

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="AI service error. Please try again later."
        )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", "8000"))
    )
