"""A03 Example: Lazy generator pipeline."""
def gen_squares(n):
    for i in range(n):
        yield i * i

print(list(gen_squares(5)))
