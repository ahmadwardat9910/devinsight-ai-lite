"""In-memory storage, search, sorting and summary."""
from collections import Counter

from .models import PRIORITIES, Issue, ValidationError

SORT_KEYS = {
    "id": lambda issue: issue.id,
    "title": lambda issue: issue.title.lower(),
    "priority": lambda issue: (-PRIORITIES.index(issue.priority), issue.id),
}


class IssueRepository:
    """Keeps valid issues in a dictionary keyed by ID."""

    def __init__(self):
        self._issues = {}

    def add(self, issue):
        if issue.id in self._issues:
            raise ValidationError(f"duplicate id: {issue.id}")
        self._issues[issue.id] = issue

    def load(self, records):
        """Add every valid record and return the list of error messages."""
        errors = []
        for number, record in enumerate(records, start=1):
            try:
                self.add(Issue.from_dict(record))
            except ValidationError as error:
                errors.append(f"record {number}: {error}")
        return errors

    def get(self, issue_id):
        return self._issues.get(issue_id)

    def search(self, keyword):
        keyword = keyword.strip().lower()
        return [i for i in self._issues.values() if keyword in i.title.lower()]

    def sorted_by(self, key="id"):
        if key not in SORT_KEYS:
            raise ValueError(f"unknown sort key: {key}")
        return sorted(self._issues.values(), key=SORT_KEYS[key])

    def summary(self):
        issues = self._issues.values()
        return {
            "total": len(self._issues),
            "by_status": dict(Counter(i.status for i in issues)),
            "by_priority": dict(Counter(i.priority for i in issues)),
        }
