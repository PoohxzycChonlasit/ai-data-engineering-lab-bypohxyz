def verify(m):
    from copy import deepcopy
    a={'line_id':'1','customer':'X','quantity':'2','price':'10'}
    rows=[a,dict(a),{'line_id':'2','customer':'X','quantity':'bad','price':'1'},{'line_id':'3','customer':'Y','quantity':'1','price':'0'},{'line_id':'4','customer':' ','quantity':'1','price':'1'}]
    old=deepcopy(rows)
    good,bad=m.clean(rows)
    assert good==[{**a,'quantity':2,'price':10},{**rows[3],'quantity':1,'price':0}]
    assert bad==[rows[1],rows[2],rows[4]]
    assert rows==old and len(good)+len(bad)==len(rows)
    assert m.clean([])==([],[])
