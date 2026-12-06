import psycopg

from settings import DATABASE_URL


def insert_customer(name: str, surname: str, email: str) -> int:
    """Insert a customer and return the generated customer ID."""
    with psycopg.connect(DATABASE_URL) as connection:
        result = connection.execute(
            """
            INSERT INTO customer (name, surname, email)
            VALUES (%s, %s, %s)
            RETURNING customer_id
            """,
            (name, surname, email),
        ).fetchone()

        if result is None:
            raise RuntimeError("The insert did not return a customer ID")

        return result[0]


def update_customer(
    customer_id: int,
    name: str | None = None,
    surname: str | None = None,
    email: str | None = None,
) -> bool:
    """Update supplied fields. Return True if the customer exists."""
    if name is None and surname is None and email is None:
        raise ValueError("At least one field must be supplied")

    with psycopg.connect(DATABASE_URL) as connection:
        cursor = connection.execute(
            """
            UPDATE customer
            SET name    = COALESCE(%s, name),
                surname = COALESCE(%s, surname),
                email   = COALESCE(%s, email)
            WHERE customer_id = %s
            """,
            (name, surname, email, customer_id),
        )
        return cursor.rowcount > 0


def delete_customer(customer_id: int) -> bool:
    """Delete a customer. Return True if the customer existed."""
    with psycopg.connect(DATABASE_URL) as connection:
        cursor = connection.execute(
            "DELETE FROM customer WHERE customer_id = %s",
            (customer_id,),
        )
        return cursor.rowcount > 0


def list_customers() -> list[tuple[int, str, str, str]]:
    """Return all customers, ordered by customer ID."""
    with psycopg.connect(DATABASE_URL) as connection:
        return connection.execute(
            """
            SELECT customer_id, name, surname, email
            FROM customer
            ORDER BY customer_id
            """
        ).fetchall()


def delete_all_customers() -> int:
    """Delete every customer and return the number of deleted rows.

    This permanently deletes all customer data from the configured database.
    Use it only when the database contains disposable test data.
    """
    with psycopg.connect(DATABASE_URL) as connection:
        cursor = connection.execute("DELETE FROM customer")
        return cursor.rowcount
