from pydantic import BaseModel, Field


class ImportRequest(BaseModel):
    text: str = Field(min_length=10, max_length=8000)


class Exercise(BaseModel):
    name: str
    sets: int | None = None
    reps_min: int | None = None
    reps_max: int | None = None
    rest_seconds: int | None = None
    notes: str | None = None


class WorkoutDraft(BaseModel):
    title: str
    exercises: list[Exercise]
    warnings: list[str]