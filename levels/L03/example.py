"""L03 Type-Along Example: Aggregating list[dict] with Python dict."""
rows = [
    {"customer": "X", "quantity": "2", "price": "10"},
    {"customer": "X", "quantity": "1", "price": "5"},
]
totals = {}
for r in rows:
    c = r["customer"]
    totals[c] = totals.get(c, 0) + int(r["quantity"]) * int(r["price"])
print(totals)
