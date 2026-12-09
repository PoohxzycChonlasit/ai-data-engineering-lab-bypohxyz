def verify(m):
    t = m.VersionedTable()
    assert t.read(0) == {}
    v1 = t.merge({"A": 100})
    v2 = t.merge({"A": 150, "B": 200})
    assert v1 == 1 and v2 == 2
    assert t.read(1) == {"A": 100}
    assert t.read() == {"A": 150, "B": 200}
