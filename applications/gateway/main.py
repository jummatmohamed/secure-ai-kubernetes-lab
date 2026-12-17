import os

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="AI Network Gateway")

INFERENCE_URL = os.getenv(
    "INFERENCE_URL",
    "http://127.0.0.1:8001/predict"
)


class Question(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(request: Question):
    try:
        response = httpx.post(
            INFERENCE_URL,
            json=request.model_dump(),
            timeout=5.0
        )

        response.raise_for_status()
        return response.json()

    except httpx.RequestError:
        raise HTTPException(
            status_code=502,
            detail="Inference service unavailable"
        )

    except httpx.HTTPStatusError:
        raise HTTPException(
            status_code=502,
            detail="Inference service returned an error"
        )