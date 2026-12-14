import json
import os

import psycopg
import pytest


@pytest.fixture(scope="session")
def db():
    with psycopg.connect(
        host=os.getenv("PGHOST", "localhost"),
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    ) as connection:
        yield connection


@pytest.fixture(scope="session")
def metadata():
    with open(os.environ["BACKUP_METADATA_PATH"]) as f:
        return json.load(f)
