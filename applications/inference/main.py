from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI Network Inference API")


class Question(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(request: Question):
    return {
        "mode": "simulated",
        "question": request.question,
        "answer": (
            "Check BGP neighbor reachability, "
            "TCP port 179, and remote AS configuration."
        )
    }