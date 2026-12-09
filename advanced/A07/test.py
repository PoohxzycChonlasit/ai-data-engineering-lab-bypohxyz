def verify(m):
    deps = {"load": ["transform"], "transform": ["extract_a", "extract_b"], "extract_a": [], "extract_b": []}
    assert m.topological_order(deps) == ["extract_a", "extract_b", "transform", "load"]

    try:
        m.topological_order({"a": ["b"], "b": ["a"]})
        assert False, "expected ValueError for cycle"
    except ValueError:
        pass
