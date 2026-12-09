"""A09 Example: Chronological split."""
series = [("2026-12-01", 10), ("2026-12-02", 20), ("2026-12-03", 30), ("2026-12-04", 40)]
cut = 3
print("train:", series[:cut], "test:", series[cut:])
