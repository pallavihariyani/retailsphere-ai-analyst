
from math import ceil


def _calculate_scores(customers, field, lower_is_better=False):

    values = [customer[field] for customer in customers]
    unique_values = sorted(set(values))
    total = len(values)

    rank_map = {}

    for value in unique_values:
        positions = [
            index + 1
            for index, current in enumerate(sorted(values))
            if current == value
        ]

        average_rank = sum(positions) / len(positions)
        rank_map[value] = average_rank

    for customer in customers:
        rank = rank_map[customer[field]]

        if lower_is_better:
            percentile = (total - rank + 1) / total
        else:
            percentile = rank / total

        customer[field + "_score"] = max(
            1, min(5, ceil(percentile * 5))
        )


def assign_customer_segments(customers):

    # Work on copies so the original data is unchanged.
    scored_customers = [customer.copy() for customer in customers]

    if not scored_customers:
        return []

    # R: Lower recency is better.
    _calculate_scores(
        scored_customers,
        "recency_days",
        lower_is_better=True
    )

    # F: Higher frequency is better.
    _calculate_scores(
        scored_customers,
        "frequency"
    )

    # M: Higher monetary value is better.
    _calculate_scores(
        scored_customers,
        "monetary_value"
    )

    for customer in scored_customers:

        r = customer["recency_days_score"]
        f = customer["frequency_score"]
        m = customer["monetary_value_score"]

        if r >= 4 and f >= 4 and m >= 4:
            segment = "Champions"

        elif r <= 2 and f >= 3:
            segment = "At Risk"

        elif f >= 4:
            segment = "Loyal Customers"

        elif m >= 4:
            segment = "Big Spenders"

        elif r >= 4:
            segment = "Recent Customers"

        elif r <= 2:
            segment = "Need Attention"

        else:
            segment = "Regular Customers"

        customer["rfm_score"] = f"{r}{f}{m}"
        customer["segment"] = segment

    return scored_customers
