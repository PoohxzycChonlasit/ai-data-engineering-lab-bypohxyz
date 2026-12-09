def verify(m):
    rows=m.totals()
    assert rows==[('A',180),('B',135),('C',200),('D',0)]
    assert sum(v for _,v in rows)==515
