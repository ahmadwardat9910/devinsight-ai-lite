"""Issue record and its validation rules."""
from dataclasses import dataclass

PRIORITIES = ("low", "medium", "high", "critical")
STATUSES = ("open", "in_progress", "resolved", "closed")


class ValidationError(Exception):
    """Raised when a raw record breaks one of the issue rules."""


@dataclass(frozen=True)
class Issue:
    id: int
    title: str
    priority: str
    status: str

    @classmethod
    def from_dict(cls, record):
        if not isinstance(record, dict):
            raise ValidationError("record must be an object")

        issue_id = record.get("id")
        # bool is a subclass of int, so it is rejected explicitly
        if not isinstance(issue_id, int) or isinstance(issue_id, bool) or issue_id <= 0:
            raise ValidationError("id must be a positive integer")

        title = record.get("title")
        if not isinstance(title, str) or not title.strip():
            raise ValidationError("title is missing or empty")

        priority = record.get("priority")
        if priority not in PRIORITIES:
            raise ValidationError(f"invalid priority: {priority!r}")

        status = record.get("status")
        if status not in STATUSES:
            raise ValidationError(f"invalid status: {status!r}")

        return cls(issue_id, title.strip(), priority, status)
