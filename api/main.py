from fastapi import FastAPI

from schemas import ImportRequest, WorkoutDraft
from parser import extract_workout


app = FastAPI(title="Workout Import API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/imports/preview", response_model=WorkoutDraft)
def preview_workout(request: ImportRequest):
    return extract_workout(request.text)