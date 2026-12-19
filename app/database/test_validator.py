
import pytest

from app.database.validator import validate_sql


def test_valid_select_query():
    query = "SELECT product_name FROM products LIMIT 5"
    assert validate_sql(query) is True


@pytest.mark.parametrize(
    "query",
    [
        "DELETE FROM products",
        "UPDATE products SET unit_price = 100",
        "INSERT INTO products (product_name) VALUES ('Test')",
        "DROP TABLE products",
    ],
)
def test_reject_unsafe_queries(query):
    with pytest.raises(ValueError):
        validate_sql(query)


def test_reject_unauthorized_table():
    query = "SELECT * FROM employee_salary"

    with pytest.raises(ValueError):
        validate_sql(query)


def test_reject_multiple_statements():
    query = "SELECT * FROM products; SELECT * FROM customers"

    with pytest.raises(ValueError):
        validate_sql(query)
