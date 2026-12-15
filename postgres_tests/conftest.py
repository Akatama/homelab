import json
import os
from datetime import datetime
from pathlib import Path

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
    ts = datetime.now().strftime("%Y%m%d")
    metadata_path = Path(f"/test-backups/blog_db-{ts}.json")

    with metadata_path.open() as f:
        return json.load(f)
