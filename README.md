# Workout Companion

A full-stack mobile fitness application that helps users track
workouts and convert unstructured workout captions into
structured, editable exercise routines.

## Motivation

Fitness routines are frequently shared through social media
and other online platforms. Manually transferring exercises,
sets and repetitions into a workout tracker can be time-consuming.

This project simplifies that process through automated text extraction.

## Features

- Mobile workout tracking
- Text-based workout importing
- Exercise name, set and repetition extraction
- Support for repetition ranges
- Rest duration conversion
- Bullet-point and numbered-list support
- Editable workout previews
- Input validation and error handling
- Supabase workout storage

## Technology Stack

| Component | Technology |
|---|---|
| Mobile application | React Native, Expo, TypeScript |
| Backend | Python, FastAPI |
| Validation | Pydantic |
| Database | Supabase, PostgreSQL |
| Testing | Pytest, HTTPX |
| Continuous integration | GitHub Actions |

## Architecture

```mermaid
flowchart TD
    A[React Native Mobile App] -->|POST /imports/preview| B[FastAPI]
    B --> C[Pydantic Validation]
    C --> D[Workout Parser]
    D -->|Structured Workout JSON| A
    A -->|Review and Save| E[Supabase PostgreSQL]
```

## Project Structure

```text
workout-app/
├── .github/workflows/
├── api/
│   ├── main.py
│   ├── parser.py
│   ├── schemas.py
│   ├── requirements.txt
│   ├── requirements-dev.txt
│   └── tests/
├── mobile/
│   ├── screens/
│   ├── lib/
│   └── App.tsx
└── README.md
```

## Getting Started

### Backend

Requires Python 3.11.

```bash
cd api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0
```

Interactive API documentation:

http://localhost:8000/docs

### Mobile Application

In a separate terminal:

```bash
cd mobile
npm ci
npx expo start
```

Configure the required API and Supabase environment variables
before running the mobile app.

Saving workouts requires a configured Supabase database,
including the relevant tables and database functions.

When using Expo Go on a physical device, configure the API
URL using the development computer's local network IP address.

## Example API Request

```bash
curl -X POST http://localhost:8000/imports/preview \
  -H "Content-Type: application/json" \
  -d '{"text": "Leg Day: Squats 3x10, Hip Thrusts 4x12"}'
```

The API returns a structured workout draft that the user
can review and edit before saving.

## Automated Testing

```bash
cd api
pip install -r requirements-dev.txt
python -m pytest -v
```

The backend includes 12 automated tests covering:

- API endpoint availability
- Single and multiple exercise extraction
- Repetition ranges
- Rest duration conversion
- Invalid and empty input
- Bullet-point and numbered-list parsing
- API integration and request validation

GitHub Actions is configured to execute the backend test
suite on pushes and pull requests.

## Current Limitations

- Text extraction uses rule-based regular expressions.
- Unfamiliar workout formats may require manual correction.
- Rest durations are currently applied at workout level.
- Full mobile functionality requires Supabase configuration.

## Future Improvements

- More flexible natural-language workout extraction
- Exercise-specific rest periods
- Expanded automated test coverage
- Enhanced progress tracking
- Improved deployment and database setup documentation

## Author

Nomsa Malaba

GitHub: https://github.com/Nomsa02