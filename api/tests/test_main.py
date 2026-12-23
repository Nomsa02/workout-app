from fastapi.testclient import TestClient
from main import app
from parser import extract_workout

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_extract_single_exercise():
    result = extract_workout("Squats 3x10")

    assert len(result.exercises) == 1
    assert result.exercises[0].name == "Squats"
    assert result.exercises[0].sets == 3
    assert result.exercises[0].reps_min == 10
    assert result.exercises[0].reps_max == 10


def test_extract_multiple_exercises():
    result = extract_workout("Squats 3x10, Lunges 4x12")

    assert len(result.exercises) == 2
    assert result.exercises[0].name == "Squats"
    assert result.exercises[1].name == "Lunges"

def test_extract_rep_range():
    result = extract_workout("Hip Thrusts 4x8-12")

    exercise = result.exercises[0]

    assert exercise.sets == 4
    assert exercise.reps_min == 8
    assert exercise.reps_max == 12


def test_convert_rest_minutes():
    result = extract_workout(
        "Squats 3x10, Rest 2 minutes"
    )

    assert result.exercises[0].rest_seconds == 120


def test_invalid_exercise():
    result = extract_workout("Squats 0x10")

    assert len(result.exercises) == 0
    assert len(result.warnings) > 0


def test_empty_input():
    result = extract_workout("")

    assert len(result.exercises) == 0
    assert len(result.warnings) > 0


def test_api_invalid_input():
    response = client.post(
        "/imports/preview",
        json={"text": ""}
    )

    assert response.status_code == 422

def test_preview_workout_endpoint():
    response = client.post(
        "/imports/preview",
        json={
            "text": "Leg Day: Squats 3x10, Lunges 4x12"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Leg Day"
    assert len(data["exercises"]) == 2
    assert data["exercises"][0]["name"] == "Squats"
    assert data["exercises"][0]["sets"] == 3
    assert data["exercises"][0]["reps_min"] == 10
    assert data["warnings"] == []

def test_extract_alternative_format():
    result = extract_workout("Squats 3 sets of 10")

    assert len(result.exercises) == 1
    assert result.exercises[0].sets == 3
    assert result.exercises[0].reps_min == 10

def test_extract_bullet_point_workout():
    text = """
    • Squats 3x10
    • Hip Thrusts 4x12
    • Lunges 3x10
    """

    result = extract_workout(text)

    assert len(result.exercises) == 3
    assert result.exercises[0].name == "Squats"
    assert result.exercises[1].name == "Hip Thrusts"
    assert result.exercises[2].name == "Lunges"

def test_extract_numbered_workout():
    text = """
    1. Squats 3x10
    2. Hip Thrusts 4x12
    3. Lunges 3x10
    """

    result = extract_workout(text)

    assert len(result.exercises) == 3
    assert result.exercises[0].name == "Squats"
    assert result.exercises[1].name == "Hip Thrusts"
    assert result.exercises[2].name == "Lunges"
    assert result.warnings == []