# DevInsight AI Lite

Field Training 2026/2027

## Students

| Name | GitHub username |
|------|-----------------|
| AHMAD| ahmadwardat9910 |

## Week 01: Python Issue-Processing Utility

Reads issue records from JSON, validates them, searches, sorts and summarizes them.
All records are fictional.

### Setup

Requires Python 3.8 or newer. No external packages.

    python -m venv .venv
    # Windows:     .venv\Scripts\activate
    # Linux/macOS: source .venv/bin/activate

### Run

    python main.py data/valid_issues.json --sort priority
    python main.py data/valid_issues.json --search login
    python main.py data/invalid_issues.json
    python main.py data/empty.json

Sample output: [docs/sample_output.txt](docs/sample_output.txt)

### Rules

- `id`: positive integer, unique
- `title`: non-empty text
- `priority`: low, medium, high, critical
- `status`: open, in_progress, resolved, closed

### Structure

- `models.py`: `Issue` class and validation
- `repository.py`: `IssueRepository` (store, search, sort, summary)
- `storage.py`: JSON reading and file errors
- `main.py`: command-line input and output

### Complexity

`IssueRepository.get(id)` and the duplicate-ID check use a dictionary, so they take
O(1) time on average. With a list, each check would scan all records: O(n), and
O(n^2) for loading n records instead of O(n).

For comparison, `search` scans every title (O(n * m), where m is the title length)
and `sorted_by` is O(n log n) comparisons.

## Week 02: Requirements and Design

- [SRS](docs/week02/SRS.md)
- [Backlog](docs/week02/backlog.md)
- [Diagrams](docs/week02/diagrams.md)
- [Project board](https://github.com/users/ahmadwardat9910/projects/1)

## Week 03: Backend and Database

- [Setup, run and API](docs/week03/api.md)
- [Sample requests and responses](docs/week03/samples.md)

## Week 04: Web Interface

- [Run instructions and screenshots](docs/week04/web.md)

## Week 05: Issue Classifier

- [Dataset and method](docs/week05/dataset.md)
- [Evaluation results](docs/week05/results.md)

## Week 06: Integration

- [Accounts and suggestions](docs/week06/integration.md)
- [Duplicate detection screenshot](docs/week06/screenshots/duplicates.png)

## Week 07: Testing and Deployment

- Live application: https://devinsight-ai-lite-3bb1.onrender.com
- [Deployment and verification](docs/week07/deployment.md)
