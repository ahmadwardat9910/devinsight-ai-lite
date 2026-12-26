"""Command-line entry point."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from devinsight.repository import SORT_KEYS, IssueRepository  # noqa: E402
from devinsight.storage import DataFileError, read_records  # noqa: E402


def show(issues):
    if not issues:
        print("  (no issues)")
    for i in issues:
        print(f"  #{i.id:<3} [{i.priority:<8}] {i.status:<11} {i.title}")


def main():
    parser = argparse.ArgumentParser(description="DevInsight issue utility")
    parser.add_argument("file", help="JSON file with issue records")
    parser.add_argument("--search", help="keyword to look for in titles")
    parser.add_argument("--sort", choices=SORT_KEYS, default="id")
    args = parser.parse_args()

    try:
        records = read_records(args.file)
    except DataFileError as error:
        print(f"Error: {error}")
        return 1

    repository = IssueRepository()
    errors = repository.load(records)

    if errors:
        print("Rejected records:")
        for error in errors:
            print(f"  {error}")

    if args.search is not None:
        print(f"\nSearch results for '{args.search}':")
        show(repository.search(args.search))

    print(f"\nIssues sorted by {args.sort}:")
    show(repository.sorted_by(args.sort))

    summary = repository.summary()
    print(f"\nSummary: {summary['total']} issues")
    print(f"  by status:   {summary['by_status']}")
    print(f"  by priority: {summary['by_priority']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
