# DevInsight AI Lite

Field Training 2026/2027. A small issue tracker that suggests a category and warns
about possible duplicates.

**Live application:** https://devinsight-ai-lite-3bb1.onrender.com
(a free service: the first request after a pause can take about a minute)

## Students

| Name | GitHub username |
|------|-----------------|
| AHMAD | ahmadwardat9910 |

## Features
- Create, view, edit and delete issues; change status and priority
- Search and filter
- Reporter and developer accounts with access checks
- Category suggestion (TF-IDF + Logistic Regression) and duplicate suggestions

## Setup (PowerShell)
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    $env:DEV_USERNAME = "choose_a_name"
    $env:DEV_PASSWORD = "choose-a-password"
    uvicorn devinsight.api:app --app-dir src

Open http://127.0.0.1:8000 (API documentation: `/docs`). The developer password
needs at least 8 characters.

## Test
    pytest

## Final documentation
- [Architecture, database and API](docs/week08/architecture.md)
- [Requirements and evidence](docs/week08/requirements-audit.md)
- [Known limitations](docs/week08/limitations.md)
- [Response times](docs/week08/performance.md)
- [Demonstration plan](docs/week08/demo.md)
- [Contribution record](docs/week08/contributions.md)

## Weekly work
| Week | Work |
|------|------|
| 01 | [Python utility sample output](docs/sample_output.txt), run with `python main.py data/valid_issues.json` |
| 02 | [SRS](docs/week02/SRS.md), [backlog](docs/week02/backlog.md), [diagrams](docs/week02/diagrams.md), [project board](https://github.com/users/ahmadwardat9910/projects/1) |
| 03 | [API](docs/week03/api.md), [samples](docs/week03/samples.md) |
| 04 | [Web interface and screenshots](docs/week04/web.md) |
| 05 | [Dataset and method](docs/week05/dataset.md), [evaluation](docs/week05/results.md) |
| 06 | [Accounts and suggestions](docs/week06/integration.md) |
| 07 | [Deployment and verification](docs/week07/deployment.md) |
