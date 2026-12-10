def _whole_int(value):
    """Accept an int or integer-form string; reject bools and fractional values."""
    if type(value) is int:
        return value
    if isinstance(value, str):
        return int(value.strip())
    raise TypeError("expected an integer or integer-form string")

def revenue_by_customer(rows):
    totals = {}
    for row in rows:
        try:
            customer = row["customer"]
            amount = _whole_int(row["quantity"]) * _whole_int(row["price"])
        except (KeyError, TypeError, ValueError):
            continue
        if customer:
            totals[customer] = totals.get(customer, 0) + amount
    return totals

def clean_and_sum(rows):
    totals, seen = {}, set()
    rejected = 0
    for row in rows:
        try:
            key, customer = row["order_id"], row["customer"]
            quantity, price = _whole_int(row["quantity"]), _whole_int(row["price"])
            if not key or not customer or quantity <= 0 or price < 0 or key in seen:
                rejected += 1; continue
        except (KeyError, TypeError, ValueError):
            rejected += 1; continue
        seen.add(key)
        totals[customer] = totals.get(customer, 0) + quantity * price
    return totals, rejected

def reconcile(actual_rows, expected_by_customer):
    actual = revenue_by_customer(actual_rows)
    keys = set(actual) | set(expected_by_customer)
    return [(k, actual.get(k, 0), expected_by_customer.get(k, 0))
            for k in sorted(keys) if actual.get(k, 0) != expected_by_customer.get(k, 0)]

def clean_records(rows):
    clean, rejected, seen = [], [], set()
    for row in rows:
        key = row.get("id")
        if not key or not row.get("customer"):
            rejected.append("missing_key"); continue
        if key in seen:
            rejected.append("duplicate_id"); continue
        try:
            amount = _whole_int(row.get("amount"))
        except (TypeError, ValueError):
            rejected.append("invalid_amount"); continue
        if amount <= 0:
            rejected.append("nonpositive_amount"); continue
        seen.add(key)
        clean.append({"id": key, "customer": row["customer"], "amount": amount})
    return clean, rejected

from datetime import date
from math import isfinite

def daily_sales(rows, as_of):
    cutoff=date.fromisoformat(as_of)
    groups={}; seen=set()
    for row in rows:
        try:
            key=row['order_id']; customer=row['customer']; day=date.fromisoformat(row['day']); raw_amount=row['amount']; status=row['status']
            if isinstance(raw_amount,bool): continue
            amount=float(raw_amount)
        except (KeyError,TypeError,ValueError,OverflowError):
            continue
        if not key or not customer or not isfinite(amount) or amount<0 or day>cutoff or status!='paid' or key in seen:
            continue
        seen.add(key)
        g=groups.setdefault(day,{'day':day.isoformat(),'order_count':0,'revenue':0.0,'_customers':set()})
        g['order_count']+=1; g['revenue']+=amount; g['_customers'].add(customer)
    result=[]
    for day in sorted(groups):
        row=groups[day]; customers=row.pop('_customers'); row['distinct_customers']=len(customers); result.append(row)
    return result
