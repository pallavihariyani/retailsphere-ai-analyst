
METRICS = {
    "revenue": {
        "description": "Total sales value after discounts",
        "formula": "SUM(order_items.quantity * order_items.unit_price - order_items.discount_amount)",
        "tables": ["order_items", "orders"],
        "synonyms": ["sales", "total sales", "turnover"],
        "aggregation": "SUM"
    },

    "profit": {
        "description": "Revenue minus product cost",
        "formula": "SUM(order_items.quantity * (order_items.unit_price - order_items.unit_cost) - order_items.discount_amount)",
        "tables": ["order_items", "orders"],
        "synonyms": ["gross profit", "earnings"],
        "aggregation": "SUM"
    },

    "orders": {
        "description": "Total number of distinct orders",
        "formula": "COUNT(DISTINCT orders.order_id)",
        "tables": ["orders"],
        "synonyms": ["order count", "number of orders"],
        "aggregation": "COUNT"
    },

    "customers": {
        "description": "Number of unique customers",
        "formula": "COUNT(DISTINCT orders.customer_id)",
        "tables": ["orders"],
        "synonyms": ["buyers", "customer count"],
        "aggregation": "COUNT"
    },

    "quantity": {
        "description": "Total quantity of products sold",
        "formula": "SUM(order_items.quantity)",
        "tables": ["order_items"],
        "synonyms": ["units sold", "items sold"],
        "aggregation": "SUM"
    }
}


DIMENSIONS = {
    "product": {
        "table": "products",
        "column": "product_name",
        "description": "Individual product",
        "synonyms": ["item", "sku"]
    },

    "category": {
        "table": "products",
        "column": "category",
        "description": "Product category",
        "synonyms": ["product type", "product group"]
    },

    "customer": {
        "table": "customers",
        "column": "customer_id",
        "description": "Individual customer",
        "synonyms": ["buyer", "client"]
    },

    "region": {
        "table": "customers",
        "column": "region",
        "description": "Customer geographical region",
        "synonyms": ["location", "area"]
    },

    "date": {
        "table": "orders",
        "column": "order_date",
        "description": "Order date",
        "synonyms": ["day", "month", "year", "period"]
    }
}


TABLES = {
    "customers": {
        "description": "Customer information",
        "primary_key": "customer_id"
    },

    "products": {
        "description": "Product catalogue",
        "primary_key": "product_id"
    },

    "orders": {
        "description": "Order transactions",
        "primary_key": "order_id"
    },

    "order_items": {
        "description": "Individual products within orders",
        "primary_key": "order_item_id"
    },

    "payments": {
        "description": "Payment transactions",
        "primary_key": "payment_id"
    },

    "inventory": {
        "description": "Current stock information",
        "primary_key": "inventory_id"
    }
}


RELATIONSHIPS = [
    {
        "from": "orders.customer_id",
        "to": "customers.customer_id",
        "type": "many_to_one"
    },
    {
        "from": "order_items.order_id",
        "to": "orders.order_id",
        "type": "many_to_one"
    },
    {
        "from": "order_items.product_id",
        "to": "products.product_id",
        "type": "many_to_one"
    }
]
