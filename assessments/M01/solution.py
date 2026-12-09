"""Answer Key for M01 — Mock Exam Variant A"""
from datetime import date


def sec1_region_revenue(db):
    sql = """
        SELECT r.region, COALESCE(SUM(o.qty * o.price), 0) AS total_revenue
        FROM regions r
        LEFT JOIN orders o ON r.region = o.region
        GROUP BY r.region
        ORDER BY r.region
    """
    return db.execute(sql).fetchall()


def sec2_clean_dedup_revenue(rows):
    seen = set()
    totals = {}
    for r in rows:
        try:
            oid = int(r["order_id"])
            qty = int(r["qty"])
            price = int(r["price"])
            cust = str(r["customer"]).strip()
        except (ValueError, TypeError, KeyError):
            continue
        if not cust or qty <= 0 or price < 0 or oid in seen:
            continue
        seen.add(oid)
        totals[cust] = totals.get(cust, 0) + qty * price
    return totals


def sec3_rfm_scaled(rows, as_of_day):
    as_of = date.fromisoformat(as_of_day)
    max_d, invs, mon = {}, {}, {}
    for r in rows:
        c = r["customer"]
        d = date.fromisoformat(r["day"])
        if c not in max_d or d > max_d[c]:
            max_d[c] = d
        invs.setdefault(c, set()).add(r["invoice"])
        mon[c] = mon.get(c, 0) + int(r["qty"]) * int(r["price"])
    custs = sorted(mon)
    if not custs:
        return []
    m_vals = [mon[c] for c in custs]
    mu = sum(m_vals) / len(m_vals)
    std = (sum((x - mu) ** 2 for x in m_vals) / len(m_vals)) ** 0.5
    return [
        {
            "customer": c,
            "recency": (as_of - max_d[c]).days,
            "frequency": len(invs[c]),
            "monetary": mon[c],
            "z_monetary": 0.0 if std == 0 else (mon[c] - mu) / std,
        }
        for c in custs
    ]
