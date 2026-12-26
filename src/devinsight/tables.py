"""Stored records, following the Week 02 ERD."""
from datetime import datetime, timezone

from sqlalchemy import CheckConstraint, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base
from .models import PRIORITIES, STATUSES

CATEGORIES = ("bug", "feature", "performance", "documentation")
ROLES = ("reporter", "developer")


def utc_now():
    return datetime.now(timezone.utc).replace(tzinfo=None)


def one_of(column, values):
    allowed = ", ".join(f"'{value}'" for value in values)
    return CheckConstraint(f"{column} IN ({allowed})", name=f"ck_{column}")


class User(Base):
    __tablename__ = "users"
    __table_args__ = (one_of("role", ROLES),)

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(20))

    issues: Mapped[list["IssueRecord"]] = relationship(back_populates="reporter")


class IssueRecord(Base):
    __tablename__ = "issues"
    __table_args__ = (
        one_of("status", STATUSES),
        one_of("priority", PRIORITIES),
        one_of("category", CATEGORIES),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    # Empty until sign-in is added
    reporter_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    title: Mapped[str] = mapped_column(String(120))
    description: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(20), default="open")
    priority: Mapped[str] = mapped_column(String(20), default="medium")
    category: Mapped[str | None] = mapped_column(String(20))
    created_at: Mapped[datetime] = mapped_column(default=utc_now)
    updated_at: Mapped[datetime] = mapped_column(default=utc_now, onupdate=utc_now)

    reporter: Mapped[User | None] = relationship(back_populates="issues")
