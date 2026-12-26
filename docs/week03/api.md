# Week 03: Backend and database

## Setup
    python -m venv .venv
    .venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
    pip install -r requirements.txt

## Run
    uvicorn devinsight.api:app --app-dir src --reload

Interactive documentation: http://127.0.0.1:8000/docs

The tables are created automatically on first start in `devinsight.db` (SQLite).
Set the `DATABASE_URL` environment variable to use another database.

## Test
    pytest

## Endpoints
| Method | Path | Success | Errors |
|--------|------|---------|--------|
| POST | /issues | 201 | 422 |
| GET | /issues | 200 | |
| GET | /issues/{id} | 200 | 404, 422 |
| PATCH | /issues/{id} | 200 | 404, 422 |
| DELETE | /issues/{id} | 204 | 404, 422 |

Real responses: [samples.md](samples.md)

## Known limitation
Sign-in and access checks are not implemented yet, so `reporter_id` is empty.
