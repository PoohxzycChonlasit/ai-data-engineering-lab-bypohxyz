"""Reference Solution for L05"""


def build_daily_summary(rows):
    """Idempotent daily aggregation: deduplicate by line_id before summing."""
    unique = {}
    for r in rows:
        lid = int(r["line_id"])
        if lid not in unique:
            unique[lid] = r

    rev = {}
    invs = {}
    for r in unique.values():
        day = r["day"]
        rev[day] = rev.get(day, 0) + int(r["quantity"]) * int(r["price"])
        invs.setdefault(day, set()).add(r["invoice"])

    result = [(d, len(invs[d]), rev[d]) for d in sorted(rev)]
    # Reconciliation invariant
    expected_total = sum(int(r["quantity"]) * int(r["price"]) for r in unique.values())
    assert sum(x[2] for x in result) == expected_total
    return result
