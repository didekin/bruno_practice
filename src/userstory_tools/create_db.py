import psycopg

from settings import DATABASE_URL, SQL_DIR


def create_customer_table() -> None:
    sql = (SQL_DIR / "customer.sql").read_bytes()

    with psycopg.connect(DATABASE_URL) as connection:
        connection.execute(sql)


if __name__ == "__main__":
    create_customer_table()
