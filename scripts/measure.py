"""Measure response times: locally with 500 issues, and on the live site."""
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "src"))

import httpx2  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from devinsight.api import create_app  # noqa: E402
from devinsight.tables import IssueRecord  # noqa: E402

LIVE = "https://devinsight-ai-lite-3bb1.onrender.com"


def timed(get, url, repeats=5):
    """Median time in milliseconds after one warm-up request."""
    get(url).raise_for_status()
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        get(url).raise_for_status()
        times.append((time.perf_counter() - start) * 1000)
    return sorted(times)[repeats // 2]


def main():
    lines = ["# Response times", "", "Median of 5 requests after a warm-up request.", "",
             "| Where | Request | Time (ms) |", "|-------|---------|-----------|"]
    with tempfile.TemporaryDirectory() as folder:
        app = create_app(f"sqlite:///{Path(folder) / 'load.db'}")
        with TestClient(app) as client:
            with app.state.sessions() as session:
                session.add_all(IssueRecord(title=f"Issue {n}", description="Sample load record.")
                                for n in range(500))
                session.commit()
            for path in ("/", "/?q=issue"):
                lines.append(f"| Local, 500 issues | GET {path} | {timed(client.get, path):.0f} |")
    for path in ("/health", "/"):
        duration = timed(lambda url: httpx2.get(url, timeout=120), LIVE + path)
        lines.append(f"| Live (Render Free) | GET {path} | {duration:.0f} |")
    text = "\n".join(lines) + "\n"
    (ROOT / "docs" / "week08" / "performance.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
