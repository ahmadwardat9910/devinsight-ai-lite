# Architecture, database and API

```mermaid
flowchart LR
    B[Browser] -->|HTTPS| R[FastAPI on Render]
    R --> P[Web pages and JSON API]
    P --> A[Session and access checks]
    P --> M[Category model and TF-IDF similarity]
    P --> D[(PostgreSQL on Neon / SQLite locally)]
```

## Database
```mermaid
erDiagram
    users ||--o{ issues : reports
    users {
        int id PK
        string username UK
        string password_hash
        string role
    }
    issues {
        int id PK
        int reporter_id FK
        string title
        string description
        string status
        string priority
        string category
        datetime created_at
        datetime updated_at
    }
```

## Code
| File | Responsibility |
|------|----------------|
| `api.py` | application setup and JSON API |
| `web.py`, `templates/` | web pages |
| `auth.py`, `deps.py` | passwords, permissions, request helpers |
| `schemas.py` | input validation |
| `tables.py`, `database.py` | storage |
| `ml.py` | category and duplicate suggestions |
| `models.py`, `repository.py`, `storage.py` | Week 01 utility |

## Design decisions
- One application serves pages and API, so both use the same validation.
- The model is small and runs inside the application, with no paid service.
- Suggestions never save anything by themselves: the user decides.

API table: [backend and database](../week03/api.md). Model evaluation:
[results](../week05/results.md). Deployment: [instructions](../week07/deployment.md).
