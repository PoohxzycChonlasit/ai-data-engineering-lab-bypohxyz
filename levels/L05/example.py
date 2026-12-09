"""L05 Type-Along Example: Demonstrating Idempotency."""
def transform(rows):
    seen = {}
    for r in rows:
        seen[r["line_id"]] = r
    return sum(int(r["quantity"]) * int(r["price"]) for r in seen.values())

data = [{"line_id": 1, "quantity": 2, "price": 50}]
print(transform(data) == transform(data + data))
