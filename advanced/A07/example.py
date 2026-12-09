"""A07 Example: Simple dependency graph."""
deps = {"extract": [], "transform": ["extract"], "load": ["transform"]}
print("Roots:", [k for k, v in deps.items() if not v])
