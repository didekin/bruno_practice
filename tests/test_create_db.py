import os

import psycopg


def test_connect_to_osplus_simulation() -> None:
    database_url = os.environ["OSPLUS_DATABASE_URL"]

    with psycopg.connect(database_url, connect_timeout=5) as connection:
        result = connection.execute("SELECT current_database()").fetchone()

    assert result is not None
    assert result[0] == "osplus_simulation"
