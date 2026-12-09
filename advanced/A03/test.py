import types


def verify(m):
    rows = [{"quantity": 1, "price": 30}, {"quantity": 3, "price": 50}]
    g = m.stream_high_value(rows, 100)
    assert isinstance(g, types.GeneratorType)
    assert list(g) == [{"quantity": 3, "price": 50}]

    state = {"n": 0}
    def flaky():
        state["n"] += 1
        if state["n"] < 3:
            raise RuntimeError("transient")
        return "ok"
    assert m.retry_call(flaky, max_attempts=3) == "ok"
