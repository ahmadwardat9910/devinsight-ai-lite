"""Database engine setup."""
import os

from sqlalchemy import create_engine, event
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DEFAULT_URL = "sqlite:///devinsight.db"


class Base(DeclarativeBase):
    pass


def make_engine(url=None):
    url = url or os.getenv("DATABASE_URL", DEFAULT_URL)
    is_sqlite = url.startswith("sqlite")
    args = {"check_same_thread": False} if is_sqlite else {}
    engine = create_engine(url, connect_args=args)

    if is_sqlite:
        # SQLite ignores foreign keys unless each connection enables them
        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

    return engine


def make_session_factory(engine):
    return sessionmaker(bind=engine, expire_on_commit=False)
