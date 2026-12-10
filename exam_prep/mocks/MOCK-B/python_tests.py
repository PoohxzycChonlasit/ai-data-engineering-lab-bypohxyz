import importlib.util,sys
from pathlib import Path
def main(path):
    spec=importlib.util.spec_from_file_location('candidate',path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    rows=[{'book_id':'A','branch':'N','copies':'4'},{'book_id':'A','branch':'N','copies':'99'},{'book_id':'B','branch':'S','copies':'2'},{'book_id':'C','branch':'S','copies':'-1'},{'book_id':'D','branch':'N','copies':'bad'}]
    assert m.reconcile_inventory(rows,{'A':4,'B':3,'Z':0})==({'A':4,'B':2},[('B',2,3)])
    assert m.reconcile_inventory([],{})==({},[])
    assert m.reconcile_inventory([{'book_id':'A','branch':'N','copies':0}],{'A':1})==({'A':0},[('A',0,1)])
    import math
    invalid_then_valid=[{'book_id':'X','branch':'N','copies':math.inf}, {'book_id':'X','branch':'N','copies':'3'}, {'book_id':'Y','branch':'N','copies':2.5}, {'book_id':'Z','branch':'N','copies':True}, {'book_id':'W','branch':'N','copies':math.nan}]
    assert m.reconcile_inventory(invalid_then_valid,{'X':3})==({'X':3},[])
    print('PASS mock B Python tests')
if __name__=='__main__': main(sys.argv[1] if len(sys.argv)>1 else str(Path(__file__).with_name('python_solution.py')))
