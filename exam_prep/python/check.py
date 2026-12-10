import importlib.util
from pathlib import Path
import sys

def verify(m):
    import math
    rows = [{'customer':'A','quantity':'2','price':'10'}, {'customer':'A','quantity':'1','price':'5'}, {'customer':'B','quantity':'3','price':'4'}]
    assert m.revenue_by_customer(rows) == {'A':25,'B':12}
    assert m.revenue_by_customer([]) == {}
    assert m.revenue_by_customer(rows+[{'customer':'A','quantity':'x','price':'3'}]) == {'A':25,'B':12}
    assert m.revenue_by_customer(rows+[{'customer':'A','quantity':math.inf,'price':3}, {'customer':'A','quantity':2.5,'price':3}, {'customer':'A','quantity':True,'price':3}]) == {'A':25,'B':12}
    raw=[{'order_id':'o1','customer':'A','quantity':'2','price':'5'}, {'order_id':'o1','customer':'A','quantity':'9','price':'9'}, {'order_id':'o2','customer':'B','quantity':'0','price':'7'}, {'order_id':'o3','customer':'B','quantity':'3','price':'2'}]
    raw += [{'order_id':'o4','customer':'C','quantity':math.inf,'price':3}, {'order_id':'o4','customer':'C','quantity':'2','price':'3'}, {'order_id':'o5','customer':'C','quantity':2.5,'price':3}, {'order_id':'o6','customer':'C','quantity':True,'price':3}]
    assert m.clean_and_sum(raw) == ({'A':10,'B':6,'C':6},5)
    assert m.clean_and_sum([]) == ({},0)
    assert m.reconcile(rows, {'A':25,'B':13,'C':0}) == [('B',12,13)]
    assert m.reconcile([], {}) == []
    clean,rejects=m.clean_records([{'id':'1','customer':'A','amount':'5'}, {'id':'1','customer':'B','amount':'7'}, {'id':'2','customer':'','amount':'2'}, {'id':'3','customer':'C','amount':'bad'}, {'id':'4','customer':'D','amount':'0'}, {'id':'5','customer':'E','amount':math.inf}, {'id':'6','customer':'F','amount':2.5}, {'id':'7','customer':'G','amount':True}])
    assert clean == [{'id':'1','customer':'A','amount':5}]
    assert rejects == ['duplicate_id','missing_key','invalid_amount','nonpositive_amount','invalid_amount','invalid_amount','invalid_amount']
    assert m.clean_records([]) == ([],[])
    sales=[{'order_id':'o1','customer':'A','day':'2026-12-01','amount':'10','status':'paid'}, {'order_id':'o2','customer':'B','day':'2026-12-01','amount':5,'status':'paid'}, {'order_id':'o2','customer':'B','day':'2026-12-02','amount':99,'status':'paid'}, {'order_id':'o3','customer':'C','day':'bad','amount':1,'status':'paid'}, {'order_id':'o4','customer':'D','day':'2026-12-03','amount':2,'status':'paid'}]
    assert m.daily_sales(sales,'2026-12-02') == [{'day':'2026-12-01','order_count':2,'revenue':15.0,'distinct_customers':2}]
    assert m.daily_sales([],'2026-12-02') == []
    boundary=[
        {'order_id':'x','customer':'A','day':'2026-12-01','amount':'bad','status':'paid'},
        {'order_id':'x','customer':'A','day':'2026-12-02','amount':0,'status':'paid'},
        {'order_id':'future','customer':'A','day':'2026-12-03','amount':9,'status':'paid'},
        {'order_id':'future','customer':'A','day':'2026-12-02','amount':4,'status':'paid'},
        {'order_id':'y','customer':'B','day':'2026-12-01','amount':2,'status':'paid'},
    ]
    assert m.daily_sales(boundary,'2026-12-02') == [
        {'day':'2026-12-01','order_count':1,'revenue':2.0,'distinct_customers':1},
        {'day':'2026-12-02','order_count':2,'revenue':4.0,'distinct_customers':1},
    ]
    import math
    assert m.daily_sales([{'order_id':1,'customer':'A','day':'2026-12-01','amount':math.nan,'status':'paid'}],'2026-12-02') == []
    too_large=10**10000
    overflow=[{'order_id':'x','customer':'A','day':'2026-12-01','amount':too_large,'status':'paid'}, {'order_id':'x','customer':'A','day':'2026-12-01','amount':3,'status':'paid'}, {'order_id':'bool','customer':'A','day':'2026-12-01','amount':True,'status':'paid'}]
    assert m.daily_sales(overflow,'2026-12-02') == [{'day':'2026-12-01','order_count':1,'revenue':3.0,'distinct_customers':1}]
    try: m.daily_sales([], 'bad-date')
    except ValueError: pass
    else: raise AssertionError('invalid as_of must raise ValueError')

if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('starter.py')
    spec=importlib.util.spec_from_file_location('submission',path)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    verify(module); print('PASS: Python exercise checks')
