"""Reference Solution for A03"""


def stream_high_value(rows, min_amount):
    for r in rows:
        if int(r["quantity"]) * int(r["price"]) >= min_amount:
            yield r


def retry_call(fn, max_attempts=3):
    last_err = None
    for _ in range(max_attempts):
        try:
            return fn()
        except Exception as e:
            last_err = e
    raise last_err
