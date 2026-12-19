
import sqlglot
from sqlglot import exp


ALLOWED_TABLES = {
    "customers",
    "products",
    "orders",
    "order_items",
    "payments",
    "inventory",
}


def validate_sql(query: str) -> bool:
    try:
        statements = sqlglot.parse(
            query,
            read="postgres"
        )

        # Only one SQL statement is allowed
        if len(statements) != 1:
            raise ValueError("Only one SQL statement is allowed.")

        parsed_query = statements[0]

        # Only SELECT queries are allowed
        if not isinstance(parsed_query, exp.Query):
            raise ValueError("Only SELECT queries are allowed.")
        
        # Block data-modifying operations anywhere in the query
        dangerous_operations = (
            exp.Delete,
            exp.Insert,
            exp.Update,
            exp.Create,
            exp.Drop,
            exp.Alter,
        )

        for operation in dangerous_operations:
            if parsed_query.find(operation):
                raise ValueError(
                    "Query contains a forbidden SQL operation."
                )   

        # Check referenced tables
        tables = {
            table.name.lower()
            for table in parsed_query.find_all(exp.Table)
        }

        if not tables.issubset(ALLOWED_TABLES):
            raise ValueError("Query contains unauthorized tables.")

        return True

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(f"Invalid SQL query: {error}")


if __name__ == "__main__":
    safe_query = """
    SELECT product_name, unit_price
    FROM products
    LIMIT 5
    """

    unsafe_query = """
    DELETE FROM products
    """

    print("Safe query:", validate_sql(safe_query))

    try:
        validate_sql(unsafe_query)
    except ValueError as error:
        print("Unsafe query rejected:", error)

    nested_unsafe_query = """
    WITH deleted AS (
        DELETE FROM products
        RETURNING *
    )
    SELECT * FROM deleted
    """

    try:
        validate_sql(nested_unsafe_query)
    except ValueError as error:
        print("Nested unsafe query rejected:", error)

    unauthorized_query = """
    SELECT * FROM employee_salary
    """

    try:
        validate_sql(unauthorized_query)
    except ValueError as error:
        print("Unauthorized table rejected:", error)
