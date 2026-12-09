"""A05 Example: Deterministic hash partitioning."""
keys = ["A", "B", "C", "A", "A", "A"]
counts = [0, 0]
for k in keys:
    counts[sum(ord(c) for c in k) % 2] += 1
print(counts)
