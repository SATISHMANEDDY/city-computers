import os
from functools import lru_cache

from sqlalchemy import create_engine
from sqlalchemy.engine import URL, make_url
from sqlalchemy.orm import Session


def database_url() -> URL:
    value = os.environ.get("DATABASE_URL")
    if not value:
        raise RuntimeError("Set DATABASE_URL for the City Computers database")
    url = make_url(value)
    if url.drivername != "postgresql+psycopg":
        raise ValueError("DATABASE_URL must use postgresql+psycopg")
    return url


@lru_cache
def engine():
    return create_engine(
        database_url(), pool_pre_ping=True, connect_args={"connect_timeout": 3}
    )


def session():
    with Session(engine()) as db:
        yield db
