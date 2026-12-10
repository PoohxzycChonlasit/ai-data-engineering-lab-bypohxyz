import importlib.util,sys
from pathlib import Path
def main(path):
    spec=importlib.util.spec_from_file_location('candidate',path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    rows=[{'visit_id':1,'visitor_id':'A','clinic':'C1','visit_day':'2026-12-01','fee':'10','status':'done'}, {'visit_id':2,'visitor_id':'A','clinic':'C1','visit_day':'2026-12-03','fee':20,'status':'done'}, {'visit_id':3,'visitor_id':'B','clinic':'C2','visit_day':'bad','fee':4,'status':'done'}, {'visit_id':2,'visitor_id':'A','clinic':'C1','visit_day':'2026-12-05','fee':50,'status':'done'}, {'visit_id':4,'visitor_id':'B','clinic':'C2','visit_day':'2026-12-02','fee':5,'status':'cancelled'}]
    expected=[{'clinic':'C1','visit_count':2,'revenue':30.0,'unique_visitors':1,'days_since_latest':2}]
    rows += [{'visit_id':8,'visitor_id':'B','clinic':'C2','visit_day':'2026-12-04','fee':-1,'status':'done'}, {'visit_id':8,'visitor_id':'B','clinic':'C2','visit_day':'2026-12-04','fee':9,'status':'done'}, {'visit_id':9,'visitor_id':'C','clinic':'C2','visit_day':'2026-12-04','fee':'nan','status':'done'}]
    assert m.clinic_summary(rows,'2026-12-05')==expected+[{'clinic':'C2','visit_count':1,'revenue':9.0,'unique_visitors':1,'days_since_latest':1}]
    assert m.clinic_summary([],'2026-12-05')==[]
    assert m.clinic_summary([{'visit_id':8,'visitor_id':'Z','visit_day':'2026-12-01','fee':7,'status':'done'}],'2026-12-02')==[{'clinic':'unknown','visit_count':1,'revenue':7.0,'unique_visitors':1,'days_since_latest':1}]
    too_large=10**10000
    overflow=[{'visit_id':10,'visitor_id':'A','clinic':'C1','visit_day':'2026-12-04','fee':too_large,'status':'done'}, {'visit_id':10,'visitor_id':'A','clinic':'C1','visit_day':'2026-12-04','fee':3,'status':'done'}, {'visit_id':11,'visitor_id':'B','clinic':'C1','visit_day':'2026-12-04','fee':True,'status':'done'}]
    assert m.clinic_summary(overflow,'2026-12-05')==[{'clinic':'C1','visit_count':1,'revenue':3.0,'unique_visitors':1,'days_since_latest':1}]
    print('PASS mock A Python tests')
if __name__=='__main__': main(sys.argv[1] if len(sys.argv)>1 else str(Path(__file__).with_name('python_solution.py')))
