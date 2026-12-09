def verify(m):
    tr, te = m.leak_free_scale([10.0, 20.0], [30.0])
    # train mu=15, std=5 -> test (30-15)/5 = 3.0 (proves no test leakage into mu/std)
    assert abs(tr[0] - (-1.0)) < 1e-9 and abs(tr[1] - 1.0) < 1e-9
    assert abs(te[0] - 3.0) < 1e-9
