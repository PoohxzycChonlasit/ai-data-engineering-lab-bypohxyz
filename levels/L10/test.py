def verify(m):
    from common import read_rows
    from copy import deepcopy
    rows=[{**r,'quantity':int(r['quantity']),'price':int(r['price'])} for r in read_rows()]
    old=deepcopy(rows)
    assert m.mart(rows,'2026-12-06')==[('A',2,2,180),('B',1,2,135),('C',2,1,200)]
    assert m.mart(rows,'2026-12-02')==[('A',1,1,130),('B',0,1,75)]
    assert m.mart([],'2026-12-06')==[] and rows==old
    assert sum(x[3] for x in m.mart(rows,'2026-12-06'))==515
