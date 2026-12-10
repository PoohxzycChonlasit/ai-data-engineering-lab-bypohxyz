"""Run solution, equivalent-answer, mutation, blank, and ordering checks."""
from pathlib import Path
import json
import subprocess,sys,tempfile
ROOT=Path(__file__).resolve().parents[2]; CHECK=ROOT/'exam_prep/sql/check.py'
from bank import TASKS
import check as sql_check
def call(task,file,should_pass):
    result=subprocess.run([sys.executable,'-B',str(CHECK),task,str(file)],cwd=ROOT,capture_output=True,text=True)
    if (result.returncode==0)!=should_pass:
        raise AssertionError(f'{task} expected pass={should_pass}: {result.stdout}{result.stderr}')
def main():
    expected=json.loads((ROOT/'exam_prep/sql/expected.json').read_text(encoding='utf-8'))
    if len(expected)!=48 or any(rows[0]==rows[1] for rows in expected.values()):
        raise AssertionError('every SQL task must distinguish the base and alternate fixture')
    for path in sorted((ROOT/'exam_prep/sql/solutions').glob('SQL-E*.sql')): call(path.stem,path,True)
    db=sql_check.fixture(0)
    db.execute("UPDATE orders SET customer_id='C4' WHERE store_id='S1'")
    e20=next(t[5] for t in TASKS if t[0]=='20')
    if sql_check.rows(db,e20)!=[('S1',2),('S2',2)]:
        raise AssertionError('SQL-E20 must order grouped stores by the grouped store_id')
    db.close()
    with tempfile.TemporaryDirectory(prefix='aide-sql-grade-') as td:
        td=Path(td)
        good=td/'good.sql'; good.write_text('SELECT order_id,unit_price*quantity AS line_total FROM items ORDER BY order_id,product_id;',encoding='utf-8'); call('SQL-E01',good,True)
        multiline=td/'multiline.sql'; multiline.write_text('SELECT order_id,quantity*unit_price AS line_total FROM items ORDER BY\n order_id,product_id;',encoding='utf-8'); call('SQL-E01',multiline,True)
        quoted=td/'quoted.sql'; quoted.write_text('SELECT "order_id",quantity*unit_price AS line_total FROM items ORDER BY "order_id","product_id";',encoding='utf-8'); call('SQL-E01',quoted,True)
        commented=td/'commented.sql'; commented.write_text('SELECT order_id,quantity*unit_price AS line_total FROM items /* note ORDER BY is not executable */ ORDER /* line break is allowed */ BY\n order_id,product_id;',encoding='utf-8'); call('SQL-E01',commented,True)
        wrong=td/'wrong.sql'; wrong.write_text('SELECT order_id,0 AS line_total FROM items ORDER BY order_id,product_id;',encoding='utf-8'); call('SQL-E01',wrong,False)
        missing_order=td/'missing-order.sql'; missing_order.write_text('SELECT order_id,quantity*unit_price AS line_total FROM items ORDER BY order_id;',encoding='utf-8'); call('SQL-E01',missing_order,False)
        comment_only_order=td/'comment-only-order.sql'; comment_only_order.write_text('SELECT order_id,quantity*unit_price AS line_total FROM items -- ORDER BY order_id,product_id\n;',encoding='utf-8'); call('SQL-E01',comment_only_order,False)
        repeated_order=td/'repeated-order.sql'; repeated_order.write_text('SELECT order_id,quantity*unit_price AS line_total FROM items ORDER BY order_id,order_id;',encoding='utf-8'); call('SQL-E01',repeated_order,False)
        same_key_order=td/'same-key-order.sql'; same_key_order.write_text('SELECT order_id,quantity*unit_price AS line_total FROM items ORDER BY order_id,order_id+0;',encoding='utf-8'); call('SQL-E01',same_key_order,False)
        blank=td/'blank.sql'; blank.write_text('  \n',encoding='utf-8'); call('SQL-E01',blank,False)
        hardcoded_empty=td/'hardcoded-empty.sql'; hardcoded_empty.write_text('SELECT order_id FROM orders WHERE 0 ORDER BY order_id;',encoding='utf-8'); call('SQL-E46',hardcoded_empty,False)
    print('PASS: 48 references; E20 grouped-order counterexample; multiline/quoted SQL accepted; comment, missing and ineffective tie-breaks rejected')
if __name__=='__main__': main()
