"""Answer Key for D01 Diagnostic"""


def sql_top_customers(db, min_total):
    sql = """
        SELECT customer, SUM(quantity * price) AS total
        FROM sales
        GROUP BY customer
        HAVING SUM(quantity * price) >= ?
        ORDER BY customer
    """
    return db.execute(sql, (min_total,)).fetchall()


def clean_and_sum(rows):
    total = 0
    for r in rows:
        try:
            q, p = int(r["quantity"]), int(r["price"])
        except (ValueError, TypeError, KeyError):
            continue
        if q > 0 and p > 0:
            total += q * p
    return total


def distinct_days_per_customer(rows):
    seen = {}
    for r in rows:
        seen.setdefault(r["customer"], set()).add(r["day"])
    return {c: len(ds) for c, ds in seen.items()}
