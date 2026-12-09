def verify(m):
    assert abs(m.cosine_similarity([1, 0], [1, 0]) - 1.0) < 1e-9
    assert abs(m.cosine_similarity([1, 0], [0, 1]) - 0.0) < 1e-9
    assert m.cosine_similarity([0, 0], [1, 1]) == 0.0
    assert abs(m.recall_at_k(["d1", "d2", "d3"], ["d2", "d4"], k=2) - 0.5) < 1e-9
    assert m.recall_at_k(["d1"], [], k=1) == 0.0
