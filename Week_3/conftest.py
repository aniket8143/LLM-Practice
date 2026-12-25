import sqlite3

import pytest
from fastapi.testclient import TestClient

from main import app, get_db, init_db


@pytest.fixture
def client(tmp_path):
    db_file = tmp_path / "test.db"          # fresh file for every test

    setup = sqlite3.connect(db_file)
    init_db(setup)                          # create the table
    setup.close()

    def override_get_db():
        conn = sqlite3.connect(db_file, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        finally:
            conn.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()        # teardown