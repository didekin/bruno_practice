from collections.abc import Iterator

import pytest

from userstory_tools import customer_db

TEST_CUSTOMER = ("Ada", "Lovelace", "ada@example.com")


@pytest.fixture
def customer_id() -> Iterator[int]:
    customer_id = customer_db.insert_customer(*TEST_CUSTOMER)

    try:
        yield customer_id
    finally:
        customer_db.delete_customer(customer_id)


def test_insert_and_list_customer(customer_id: int) -> None:
    customers = customer_db.list_customers()

    assert (customer_id, *TEST_CUSTOMER) in customers


def test_update_customer(customer_id: int) -> None:
    updated = customer_db.update_customer(
        customer_id,
        name="Grace",
        surname="Hopper",
        email="grace@example.com",
    )

    assert updated is True
    assert (
        customer_id,
        "Grace",
        "Hopper",
        "grace@example.com",
    ) in customer_db.list_customers()


def test_delete_customer(customer_id: int) -> None:
    deleted = customer_db.delete_customer(customer_id)

    assert deleted is True
    assert not any(
        customer[0] == customer_id for customer in customer_db.list_customers()
    )
