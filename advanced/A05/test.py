def verify(m):
    counts, ratio = m.detect_skew(["A", "A", "A", "B"], 2)
    assert sum(counts) == 4
    assert abs(ratio - 1.5) < 1e-9
    assert m.detect_skew([], 3) == ([0, 0, 0], 0.0)
