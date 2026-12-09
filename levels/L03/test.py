def verify(m):
    from copy import deepcopy
    rows=[{'customer':'Y','quantity':3,'price':7},{'customer':'Z','quantity':1,'price':8},{'customer':'Y','quantity':2,'price':2}]
    old=deepcopy(rows)
    assert m.totals(rows)=={'Y':25,'Z':8}
    assert rows==old
    assert m.totals([])=={}
    assert m.totals([{'customer':'P','quantity':1,'price':0}])=={'P':0}
