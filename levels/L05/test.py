def verify(m):
    x=[{'customer':'X','quantity':2,'price':3},{'customer':'Y','quantity':1,'price':7},{'customer':'X','quantity':1,'price':1}]
    expected={'rows':3,'total':14,'by_customer':{'X':7,'Y':7}}
    assert m.batch(x)==expected and m.batch(x)==expected
    assert m.batch([])=={'rows':0,'total':0,'by_customer':{}}
