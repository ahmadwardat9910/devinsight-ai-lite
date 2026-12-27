# Week 07: Testing and deployment

## Tests
`pytest` runs unit and API tests on temporary SQLite databases, without production
credentials. GitHub Actions runs them on every push and pull request.

## Database: Neon Free
Create a project and copy its connection string. Tables are created at first start.

## Web service: Render Free
| Setting | Value |
|---------|-------|
| Build command | `pip install -r requirements.txt` |
| Start command | `uvicorn devinsight.api:app --app-dir src --host 0.0.0.0 --port $PORT` |
| Health check path | `/health` |

Environment variables (values are kept only in Render, never in the repository):

| Name | Purpose |
|------|---------|
| `DATABASE_URL` | Neon connection string |
| `SECRET_KEY` | long random value that signs the session cookie |
| `COOKIE_SECURE` | `1` |
| `DEV_USERNAME`, `DEV_PASSWORD` | developer account |
| `PYTHON_VERSION` | `3.13.5` |

The trained model `models/category.joblib` is part of the repository. Versions in
`requirements.txt` are pinned so the server can load it.

## Limitations
A free service sleeps when idle, so the first request afterwards can take about a
minute. Its local files are temporary, which is why records are stored in Neon.

## Live verification

- URL: https://devinsight-ai-lite-3bb1.onrender.com
- CI runs: https://github.com/ahmadwardat9910/devinsight-ai-lite/actions
- A record created from a phone was still there after a manual redeploy.

![After redeploy](screenshots/after-redeploy.png)
