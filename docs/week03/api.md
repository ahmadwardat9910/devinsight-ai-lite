# Backend and database

See the [README](../../README.md) for setup and running.

The tables are created at first start. SQLite is used locally; set `DATABASE_URL`
for another database.

| Method | Path | Who | Success | Errors |
|--------|------|-----|---------|--------|
| POST | /issues | signed in | 201 | 401, 422 |
| GET | /issues | anyone | 200 | |
| GET | /issues/{id} | anyone | 200 | 404, 422 |
| PATCH | /issues/{id} | developer, or owner of an open issue | 200 | 401, 403, 404, 422 |
| DELETE | /issues/{id} | developer | 204 | 401, 403, 404 |
| POST | /suggestions | signed in | 200 | 401, 422 |
| GET | /health | anyone | 200 | |

Real responses: [samples.md](samples.md)
