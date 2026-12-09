"""Reference Solution for L10"""
from datetime import date


def build_rfm_mart(rows, as_of_day):
    """Full-history RFM: 1 row per customer, distinct invoices, days before as_of_day."""
    as_of = date.fromisoformat(as_of_day)
    max_day = {}
    invs = {}
    monetary = {}
    for r in rows:
        c = r["customer"]
        d = date.fromisoformat(r["day"])
        if c not in max_day or d > max_day[c]:
            max_day[c] = d
        invs.setdefault(c, set()).add(r["invoice"])
        monetary[c] = monetary.get(c, 0) + int(r["quantity"]) * int(r["price"])

    return [
        {
            "customer": c,
            "recency": (as_of - max_day[c]).days,
            "frequency": len(invs[c]),
            "monetary": monetary[c],
        }
        for c in sorted(monetary)
    ]


def standardize_matrix(matrix):
    """Column-wise Z-score standardization using population standard deviation."""
    if not matrix:
        return []
    n = len(matrix)
    d = len(matrix[0])
    means = [sum(row[j] for row in matrix) / n for j in range(d)]
    stds = [
        (sum((row[j] - means[j]) ** 2 for row in matrix) / n) ** 0.5
        for j in range(d)
    ]
    return [
        [0.0 if stds[j] == 0 else (row[j] - means[j]) / stds[j] for j in range(d)]
        for row in matrix
    ]
