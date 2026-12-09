"""A02 Example: Mean and Population Variance."""
xs = [2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]
mu = sum(xs) / len(xs)
var = sum((x - mu) ** 2 for x in xs) / len(xs)
print(f"mean={mu}, var={var}, std={var**0.5}")
