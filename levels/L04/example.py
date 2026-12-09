"""L04 Type-Along Example: Safe integer parsing with try/except."""
for raw in ["3", "bad", None]:
    try:
        print(int(raw))
    except (ValueError, TypeError):
        print("invalid")
