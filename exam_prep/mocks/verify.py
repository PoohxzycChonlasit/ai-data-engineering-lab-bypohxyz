"""Verify both mock keys and SQL grader equivalence/rejection behavior."""
from pathlib import Path
import shutil,subprocess,sys,tempfile
import json
from check_sql import fixture,key_queries,outer_order_terms,REQUIRED_TIE_KEYS
ROOT=Path(__file__).resolve().parents[2]; CHECK=ROOT/'exam_prep/mocks/check_sql.py'
def invoke(name,folder,ok):
    r=subprocess.run([sys.executable,'-B',str(CHECK),name,str(folder)],cwd=ROOT,capture_output=True,text=True)
    if (r.returncode==0)!=ok: raise AssertionError(f'{name} expected pass={ok}: {r.stdout}{r.stderr}')
    return r

MUTATION_CASES=[
    # MOCK-A: one contract-derived semantic mutation per question.
    {'mock':'MOCK-A','q':1,'variant':1,'sql':"SELECT l.visit_id,l.units+s.price AS line_total FROM visit_lines l JOIN services s ON s.service_id=l.service_id ORDER BY l.visit_id,l.service_id;",'witnesses':[((11,40.0),1,0),((11,41.0),0,1)]},
    {'mock':'MOCK-A','q':1,'variant':3,'sql':'SELECT l.visit_id,l.units*s.price AS line_total FROM visit_lines l JOIN services s ON s.service_id=l.service_id ORDER BY l.visit_id;','witnesses':[((11,40.0),1,1),((11,15.0),1,1)],'ordered_witness':(0,11,[(11,40.0),(11,15.0)],[(11,15.0),(11,40.0)])},
    {'mock':'MOCK-A','q':2,'variant':1,'sql':'SELECT visitor_id FROM visits ORDER BY visitor_id;','witnesses':[(('V1',),1,3)]},
    {'mock':'MOCK-A','q':3,'variant':1,'known':True,'sql':"SELECT visit_id FROM visits WHERE status='done' AND fee>100 ORDER BY visit_id;",'witnesses':[((16,),1,0)]},
    {'mock':'MOCK-A','q':4,'variant':1,'sql':"SELECT visit_id FROM visits WHERE status<>'cancelled' ORDER BY visit_id;",'witnesses':[((19,),0,1),((13,),1,0)]},
    {'mock':'MOCK-A','q':5,'variant':1,'sql':"SELECT visit_id FROM visits WHERE visit_day>'2026-12-01' AND visit_day<='2026-12-03' ORDER BY visit_id;",'witnesses':[((11,),1,0)]},
    {'mock':'MOCK-A','q':6,'variant':1,'sql':"SELECT visit_id FROM visits WHERE clinic LIKE '%C%' ORDER BY visit_id;",'witnesses':[((19,),0,1)]},
    {'mock':'MOCK-A','q':7,'variant':1,'sql':'SELECT v.visitor_id,COUNT(x.visit_id) FROM visitors v JOIN visits x ON x.visitor_id=v.visitor_id GROUP BY v.visitor_id ORDER BY v.visitor_id;','witnesses':[(('V6',0),1,0)]},
    {'mock':'MOCK-A','q':8,'variant':1,'sql':'SELECT clinic,AVG(fee) FROM visits GROUP BY clinic HAVING COUNT(*)>2 ORDER BY clinic;','witnesses':[(('C2',200.0),1,0)]},
    {'mock':'MOCK-A','q':9,'variant':1,'sql':'SELECT visitor_id,district FROM visitors ORDER BY visitor_id;','witnesses':[(('V4','unknown'),1,0)]},
    {'mock':'MOCK-A','q':10,'variant':1,'known':True,'sql':"SELECT visit_id,CASE WHEN fee>150 THEN 'high' ELSE 'regular' END FROM visits ORDER BY visit_id;",'witnesses':[((17,'high'),1,0),((17,'regular'),0,1)]},
    {'mock':'MOCK-A','q':11,'variant':1,'known':True,'sql':'SELECT visit_id FROM visits WHERE fee>=(SELECT AVG(fee) FROM visits) ORDER BY visit_id;','witnesses':[((18,),0,1)]},
    {'mock':'MOCK-A','q':12,'variant':1,'sql':'SELECT v.visitor_id FROM visitors v WHERE EXISTS(SELECT 1 FROM visits x WHERE x.visitor_id=v.visitor_id) ORDER BY v.visitor_id;','witnesses':[(('V6',),1,0)]},
    {'mock':'MOCK-A','q':13,'variant':1,'sql':'WITH ranked AS (SELECT visitor_id,visit_id,RANK() OVER(PARTITION BY visitor_id ORDER BY visit_day DESC) rn FROM visits) SELECT visitor_id,visit_id FROM ranked WHERE rn=1 ORDER BY visitor_id;','witnesses':[(('V3',14),0,1)]},
    {'mock':'MOCK-A','q':14,'variant':1,'sql':'SELECT visit_id,SUM(fee) OVER(PARTITION BY clinic ORDER BY visit_day) running_fee FROM visits ORDER BY clinic,visit_day,visit_id;','witnesses':[((14,200.0),1,0)]},
    {'mock':'MOCK-A','q':14,'variant':1,'contract_violation':True,'sql':'SELECT visit_id,SUM(fee) OVER(PARTITION BY clinic ORDER BY visit_day,visit_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_fee FROM visits ORDER BY clinic,visit_day;','witnesses':[((14,200.0),1,1)]},
    {'mock':'MOCK-A','q':14,'variant':1,'contract_violation':True,'sql':'SELECT visit_id,SUM(fee) OVER(PARTITION BY clinic ORDER BY visit_day,visit_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_fee FROM visits ORDER BY clinic,visit_day,visit_id-visit_id;','witnesses':[((14,200.0),1,1)]},
    {'mock':'MOCK-A','q':14,'variant':1,'contract_violation':True,'sql':'SELECT t.visit_id AS clinic,SUM(t.fee) OVER(PARTITION BY t.clinic ORDER BY t.visit_day,t.visit_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_fee FROM visits AS t ORDER BY t.clinic,t.visit_day;','witnesses':[((14,200.0),1,1)]},
    {'mock':'MOCK-A','q':14,'variant':1,'contract_violation':True,'sql':'SELECT t.visit_id,SUM(t.fee) OVER(PARTITION BY t.clinic ORDER BY t.visit_day,t.visit_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_fee FROM visits AS t CROSS JOIN (SELECT 1 AS visit_id) AS x ORDER BY t.clinic,t.visit_day,x.visit_id;','witnesses':[((14,200.0),1,1)]},
    {'mock':'MOCK-A','q':15,'variant':1,'known':True,'sql':'SELECT s.service_id,SUM(l.units) FROM services s JOIN visit_lines l ON l.service_id=s.service_id GROUP BY s.service_id ORDER BY s.service_id;','witnesses':[(('S5',0),1,0)]},
    {'mock':'MOCK-A','q':16,'variant':1,'sql':'SELECT visit_day,SUM(fee) revenue FROM visits GROUP BY visit_day ORDER BY visit_day;','witnesses':[(('2026-12-04',400.0),1,0),(('2026-12-04',600.0),0,1)]},
    # MOCK-B: one contract-derived semantic mutation per question.
    {'mock':'MOCK-B','q':1,'variant':1,'sql':"SELECT loan_id,date(loan_day,printf('%d days',borrowed_days-1)) due_day FROM loans ORDER BY loan_id;",'witnesses':[((31,'2026-12-31'),1,0),((35,None),1,0),((35,'2026-12-30'),0,1)]},
    {'mock':'MOCK-B','q':2,'variant':1,'sql':'SELECT genre FROM books ORDER BY genre;','witnesses':[(('Fiction',),1,2)]},
    {'mock':'MOCK-B','q':3,'variant':1,'known':True,'sql':"SELECT loan_id FROM loans WHERE status='late' AND borrowed_days>=0 ORDER BY loan_id;",'witnesses':[((31,),0,1)]},
    {'mock':'MOCK-B','q':4,'variant':1,'sql':"SELECT member_id FROM members WHERE tier<>'Basic' ORDER BY member_id;",'witnesses':[(('M7',),0,1)]},
    {'mock':'MOCK-B','q':5,'variant':1,'sql':"SELECT loan_id FROM loans WHERE loan_day>='2026-12-01' AND loan_day<'2026-12-03' ORDER BY loan_id;",'witnesses':[((22,),1,0)]},
    {'mock':'MOCK-B','q':6,'variant':1,'sql':"SELECT book_id FROM books WHERE title LIKE 'River%' ORDER BY book_id;",'witnesses':[(('BK5',),1,0)]},
    {'mock':'MOCK-B','q':7,'variant':1,'sql':'SELECT m.member_id,COUNT(l.loan_id) FROM members m JOIN loans l ON l.member_id=m.member_id GROUP BY m.member_id ORDER BY m.member_id;','witnesses':[(('M7',0),1,0)]},
    {'mock':'MOCK-B','q':8,'variant':1,'known':True,'sql':'SELECT branch,SUM(borrowed_days) FROM loans GROUP BY branch HAVING SUM(borrowed_days)>5 ORDER BY branch;','witnesses':[(('B3',5),1,0)]},
    {'mock':'MOCK-B','q':9,'variant':1,'sql':"SELECT loan_id,CASE WHEN status<>'late' THEN 'other' ELSE 'late' END FROM loans ORDER BY loan_id;",'witnesses':[((33,'other'),1,0),((33,'late'),0,1)]},
    {'mock':'MOCK-B','q':10,'variant':1,'sql':'SELECT l.loan_id,COALESCE(COUNT(b.book_id),0) FROM loans l JOIN loan_books b ON b.loan_id=l.loan_id GROUP BY l.loan_id ORDER BY l.loan_id;','witnesses':[((25,0),1,0)]},
    {'mock':'MOCK-B','q':11,'variant':1,'sql':'SELECT l.loan_id FROM loans l WHERE l.borrowed_days>=(SELECT AVG(x.borrowed_days) FROM loans x WHERE x.branch=l.branch) ORDER BY l.loan_id;','witnesses':[((22,),0,1)]},
    {'mock':'MOCK-B','q':12,'variant':1,'sql':'SELECT member_id FROM members WHERE member_id NOT IN (SELECT member_id FROM loans) ORDER BY member_id;','witnesses':[(('M7',),1,0)]},
    {'mock':'MOCK-B','q':13,'variant':1,'sql':'SELECT member_id,MAX(loan_id) FROM loans GROUP BY member_id ORDER BY member_id;','witnesses':[(('M5',26),1,0),(('M5',27),0,1)]},
    {'mock':'MOCK-B','q':14,'variant':1,'sql':'SELECT loan_id,SUM(borrowed_days) OVER(PARTITION BY branch ORDER BY loan_day) total FROM loans ORDER BY branch,loan_day,loan_id;','witnesses':[((24,3),1,0)]},
    {'mock':'MOCK-B','q':14,'variant':1,'contract_violation':True,'sql':'SELECT loan_id,SUM(borrowed_days) OVER(PARTITION BY branch ORDER BY loan_day,loan_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) total FROM loans ORDER BY branch,loan_day;','witnesses':[((24,3),1,1)]},
    {'mock':'MOCK-B','q':14,'variant':1,'contract_violation':True,'sql':'SELECT loan_id,SUM(borrowed_days) OVER(PARTITION BY branch ORDER BY loan_day,loan_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) total FROM loans ORDER BY branch,loan_day,loan_id-loan_id;','witnesses':[((24,3),1,1)]},
    {'mock':'MOCK-B','q':14,'variant':1,'contract_violation':True,'sql':'SELECT t.loan_id AS branch,SUM(t.borrowed_days) OVER(PARTITION BY t.branch ORDER BY t.loan_day,t.loan_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) total FROM loans AS t ORDER BY t.branch,t.loan_day;','witnesses':[((24,3),1,1)]},
    {'mock':'MOCK-B','q':14,'variant':1,'contract_violation':True,'sql':'SELECT t.loan_id,SUM(t.borrowed_days) OVER(PARTITION BY t.branch ORDER BY t.loan_day,t.loan_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) total FROM loans AS t CROSS JOIN (SELECT 1 AS loan_id) AS x ORDER BY t.branch,t.loan_day,x.loan_id;','witnesses':[((24,3),1,1)]},
    {'mock':'MOCK-B','q':15,'variant':1,'known':True,'sql':'SELECT b.genre,SUM(lb.days) FROM books b JOIN loan_books lb ON lb.book_id=b.book_id GROUP BY b.genre ORDER BY b.genre;','witnesses':[(('Drama',0),1,0)]},
    {'mock':'MOCK-B','q':16,'variant':1,'sql':"SELECT member_id FROM loans WHERE status='closed' GROUP BY member_id ORDER BY member_id;",'witnesses':[(('M2',),0,1)]},
    # Additional independent mutations for aggregate NULL and zero-child counting.
    {'mock':'MOCK-A','q':8,'variant':1,'sql':'SELECT clinic,AVG(fee) FROM visits GROUP BY clinic HAVING COUNT(fee)>=2 ORDER BY clinic;','witnesses':[(('C4',130.0),1,0)]},
    {'mock':'MOCK-B','q':10,'variant':1,'sql':'SELECT l.loan_id,COUNT(*) FROM loans l LEFT JOIN loan_books b ON b.loan_id=l.loan_id GROUP BY l.loan_id ORDER BY l.loan_id;','witnesses':[((25,0),1,0)]},
    # Additional endpoint, collation, NULL-date, and NULL-key equivalence witnesses.
    {'mock':'MOCK-A','q':5,'variant':1,'sql':"SELECT visit_id FROM visits WHERE visit_day>='2026-12-01' AND visit_day<'2026-12-03' ORDER BY visit_id;",'witnesses':[((12,),1,0)]},
    {'mock':'MOCK-A','q':6,'variant':1,'sql':"SELECT visit_id FROM visits WHERE substr(clinic,1,1)='C' ORDER BY visit_id;",'witnesses':[((25,),1,0)]},
    {'mock':'MOCK-A','q':13,'variant':1,'sql':'SELECT x.visitor_id,x.visit_id FROM visits x WHERE NOT EXISTS(SELECT 1 FROM visits y WHERE y.visitor_id=x.visitor_id AND (y.visit_day>x.visit_day OR (y.visit_day=x.visit_day AND y.visit_id>x.visit_id))) ORDER BY x.visitor_id;','witnesses':[(('V1',24),0,1)]},
    {'mock':'MOCK-B','q':5,'variant':1,'sql':"SELECT loan_id FROM loans WHERE loan_day>'2026-12-01' AND loan_day<='2026-12-03' ORDER BY loan_id;",'witnesses':[((21,),1,0)]},
    {'mock':'MOCK-B','q':13,'variant':1,'sql':'WITH r AS (SELECT member_id,loan_id,RANK() OVER(PARTITION BY member_id ORDER BY loan_day DESC) rn FROM loans) SELECT member_id,loan_id FROM r WHERE rn=1 ORDER BY member_id;','witnesses':[(('M3',24),0,1)]},
    {'mock':'MOCK-B','q':13,'variant':1,'sql':'SELECT l.member_id,l.loan_id FROM loans l WHERE NOT EXISTS(SELECT 1 FROM loans x WHERE x.member_id=l.member_id AND (x.loan_day>l.loan_day OR (x.loan_day=l.loan_day AND x.loan_id>l.loan_id))) ORDER BY l.member_id;','witnesses':[(('M1',34),0,1),((None,37),0,1)]},
    {'mock':'MOCK-B','q':15,'variant':1,'sql':'SELECT g.genre,COALESCE((SELECT SUM(lb.days) FROM books b JOIN loan_books lb ON lb.book_id=b.book_id WHERE b.genre=g.genre),0) total_days FROM (SELECT DISTINCT genre FROM books) g ORDER BY g.genre;','witnesses':[((None,4),1,0),((None,0),0,1)]},
    {'mock':'MOCK-B','q':16,'variant':1,'sql':"SELECT DISTINCT l.member_id FROM loans l WHERE l.status='closed' AND NOT EXISTS(SELECT 1 FROM loans x WHERE x.member_id=l.member_id AND x.status='late') ORDER BY l.member_id;",'witnesses':[((None,),0,1)]},
]

KNOWN_MUTANT_KEYS={('MOCK-A',3),('MOCK-A',10),('MOCK-A',11),('MOCK-A',15),('MOCK-B',3),('MOCK-B',8),('MOCK-B',15)}

VALID_ALTERNATIVES={
 'MOCK-A':{
  1:"SELECT l.visit_id,s.price*l.units AS line_total FROM visit_lines l JOIN services s USING(service_id) ORDER BY 1,s.service_id;",
  2:'SELECT visitor_id FROM visits GROUP BY visitor_id ORDER BY 1;',
  3:"SELECT visit_id FROM visits WHERE fee>=100 AND status='done' ORDER BY 1;",
  4:"SELECT visit_id FROM visits WHERE status='done' OR status='cancelled' ORDER BY 1;",
  5:"SELECT visit_id FROM visits WHERE visit_day>='2026-12-01' AND visit_day<='2026-12-03' ORDER BY 1;",
  6:"SELECT visit_id FROM visits WHERE substr(clinic,1,1) COLLATE NOCASE='C' ORDER BY 1;",
  7:'SELECT v.visitor_id,(SELECT COUNT(*) FROM visits x WHERE x.visitor_id=v.visitor_id) visit_count FROM visitors v ORDER BY 1;',
  8:'WITH t AS (SELECT clinic,AVG(fee) avg_fee,COUNT(*) n FROM visits GROUP BY clinic) SELECT clinic,avg_fee FROM t WHERE n>=2 ORDER BY 1;',
  9:"SELECT visitor_id,IFNULL(district,'unknown') district FROM visitors ORDER BY 1;",
  10:"SELECT visit_id,IIF(fee>=150,'high','regular') fee_band FROM visits ORDER BY 1;",
  11:'WITH a AS (SELECT AVG(fee) avg_fee FROM visits) SELECT v.visit_id FROM visits v CROSS JOIN a WHERE v.fee>a.avg_fee ORDER BY 1;',
  12:'SELECT v.visitor_id FROM visitors v LEFT JOIN visits x ON x.visitor_id=v.visitor_id WHERE x.visit_id IS NULL ORDER BY 1;',
  13:'SELECT x.visitor_id,x.visit_id FROM visits x WHERE NOT EXISTS(SELECT 1 FROM visits y WHERE y.visitor_id IS x.visitor_id AND ((y.visit_day IS NOT NULL AND x.visit_day IS NULL) OR y.visit_day>x.visit_day OR (y.visit_day IS x.visit_day AND y.visit_id>x.visit_id))) ORDER BY 1;',
  14:'SELECT visit_id,SUM(fee) OVER(PARTITION BY clinic ORDER BY visit_day,visit_id) running_fee FROM visits ORDER BY clinic,visit_day,visit_id+0;',
  15:'SELECT s.service_id,COALESCE((SELECT SUM(l.units) FROM visit_lines l WHERE l.service_id=s.service_id),0) units FROM services s ORDER BY s.service_id;',
  16:"SELECT visit_day,SUM(fee) revenue FROM visits WHERE status IN ('done') GROUP BY visit_day ORDER BY 1;",
 },
 'MOCK-B':{
  1:"SELECT loan_id,CASE WHEN borrowed_days IS NULL THEN NULL ELSE date(loan_day,printf('+%d days',borrowed_days)) END due_day FROM loans ORDER BY 1;",
  2:'SELECT genre FROM books GROUP BY genre ORDER BY 1;',
  3:"SELECT loan_id FROM loans WHERE borrowed_days>0 AND status='late' ORDER BY 1;",
  4:"SELECT member_id FROM members WHERE tier='Gold' OR tier='Silver' ORDER BY 1;",
  5:"SELECT loan_id FROM loans WHERE loan_day>='2026-12-01' AND loan_day<='2026-12-03' ORDER BY 1;",
  6:"SELECT book_id FROM books WHERE lower(title) LIKE '%river%' ORDER BY 1;",
  7:'SELECT m.member_id,(SELECT COUNT(*) FROM loans l WHERE l.member_id=m.member_id) n FROM members m ORDER BY 1;',
  8:'WITH t AS (SELECT branch,SUM(borrowed_days) total_days FROM loans GROUP BY branch) SELECT branch,total_days FROM t WHERE total_days>=5 ORDER BY 1;',
  9:"SELECT loan_id,IIF(status='late','late','other') flag FROM loans ORDER BY 1;",
  10:'SELECT l.loan_id,(SELECT COUNT(b.book_id) FROM loan_books b WHERE b.loan_id=l.loan_id) book_count FROM loans l ORDER BY 1;',
  11:'WITH a AS (SELECT branch,AVG(borrowed_days) avg_days FROM loans GROUP BY branch) SELECT l.loan_id FROM loans l JOIN a USING(branch) WHERE l.borrowed_days>a.avg_days ORDER BY 1;',
  12:'SELECT m.member_id FROM members m LEFT JOIN loans l ON l.member_id=m.member_id WHERE l.loan_id IS NULL ORDER BY 1;',
  13:'SELECT l.member_id,l.loan_id FROM loans l WHERE NOT EXISTS(SELECT 1 FROM loans x WHERE x.member_id IS l.member_id AND ((x.loan_day IS NOT NULL AND l.loan_day IS NULL) OR x.loan_day>l.loan_day OR (x.loan_day IS l.loan_day AND x.loan_id>l.loan_id))) ORDER BY 1;',
  14:'SELECT loan_id,SUM(borrowed_days) OVER(PARTITION BY branch ORDER BY loan_day,loan_id) total FROM loans ORDER BY branch,loan_day,loan_id+0;',
  15:'SELECT g.genre,COALESCE((SELECT SUM(lb.days) FROM books b JOIN loan_books lb ON lb.book_id=b.book_id WHERE b.genre IS g.genre),0) total_days FROM (SELECT DISTINCT genre FROM books) g ORDER BY g.genre;',
  16:"SELECT DISTINCT l.member_id FROM loans l WHERE l.status='closed' AND NOT EXISTS(SELECT 1 FROM loans x WHERE x.member_id IS l.member_id AND x.status='late') ORDER BY 1;",
 }
}

def normalized(rows,ordered):
    return rows if ordered else sorted(rows,key=repr)

def verify_mutation_matrix(td):
    qids={(name,q) for name in ('MOCK-A','MOCK-B') for q in range(1,17)}
    covered={(case['mock'],case['q']) for case in MUTATION_CASES}
    if covered!=qids: raise AssertionError('mutation ledger does not cover all 32 questions')
    if sum(bool(case.get('known')) for case in MUTATION_CASES)!=7: raise AssertionError('known mutation ledger count must be seven')
    if {(case['mock'],case['q']) for case in MUTATION_CASES if case.get('known')}!=KNOWN_MUTANT_KEYS:
        raise AssertionError('known false-positive set changed unexpectedly')
    folders={name:td/f'{name}-mutation-matrix' for name in ('MOCK-A','MOCK-B')}
    for name,folder in folders.items(): shutil.copytree(ROOT/'exam_prep/mocks'/name/'solutions',folder)
    killed=set()
    for index,case in enumerate(MUTATION_CASES,1):
        name=case['mock']; q=case['q']; base=ROOT/'exam_prep/mocks'/name
        reference=key_queries(base)[q-1]; expected=case['witnesses']; db=fixture(base,case['variant'])
        try:
            correct=db.execute(reference).fetchall(); mutated=db.execute(case['sql']).fetchall()
        except Exception as exc:
            raise AssertionError(f'{name} Q{q:02} mutation {index} did not execute: {exc}') from exc
        finally:
            db.close()
        ordered=bool(outer_order_terms(reference))
        same_observed_result=normalized(correct,ordered)==normalized(mutated,ordered)
        if same_observed_result and not case.get('contract_violation'):
            raise AssertionError(f'{name} Q{q:02} mutation {index} is not distinguished by its witness fixture')
        if case.get('contract_violation'):
            key=REQUIRED_TIE_KEYS[(name,q)]
            if not same_observed_result:
                raise AssertionError(f'{name} Q{q:02} contract mutation does not isolate an omitted outer tie key')
        for row,correct_count,mutated_count in expected:
            row=tuple(row)
            if correct.count(row)!=correct_count or mutated.count(row)!=mutated_count:
                raise AssertionError(f'{name} Q{q:02} witness {row!r}: expected counts {correct_count}/{mutated_count}, got {correct.count(row)}/{mutated.count(row)}')
        if 'ordered_witness' in case:
            column,value,correct_rows,mutated_rows=case['ordered_witness']
            actual_correct=[tuple(row) for row in correct if row[column]==value]
            actual_mutated=[tuple(row) for row in mutated if row[column]==value]
            if actual_correct!=correct_rows or actual_mutated!=mutated_rows:
                raise AssertionError(f'{name} Q{q:02} ordered witness mismatch: {actual_correct!r} vs {actual_mutated!r}')
        path=folders[name]/f'Q{q:02}.sql'; original=path.read_text(encoding='utf-8')
        path.write_text(case['sql'],encoding='utf-8')
        result=subprocess.run([sys.executable,'-B',str(CHECK),name,str(folders[name])],cwd=ROOT,capture_output=True,text=True)
        path.write_text(original,encoding='utf-8')
        failures=[int(line[1:3]) for line in result.stdout.splitlines() if line.startswith('Q') and ' FAIL:' in line]
        if result.returncode==0 or failures!=[q] or 'SQL score: 15/16 checks' not in result.stdout:
            raise AssertionError(f'{name} Q{q:02} mutation was not isolated by the grader: {result.stdout}{result.stderr}')
        if case.get('contract_violation'):
            key=REQUIRED_TIE_KEYS[(name,q)]
            expected_message=f'task contract requires outer ordering by tie-break key {key}'
            if expected_message not in result.stdout:
                raise AssertionError(f'{name} Q{q:02} omitted tie key was not rejected by its ordering contract: {result.stdout}')
        killed.add((name,q,index))
    return len(killed),sum(bool(case.get('known')) for case in MUTATION_CASES),sum(bool(case.get('contract_violation')) for case in MUTATION_CASES)

def verify_valid_alternatives(td):
    for name,answers in VALID_ALTERNATIVES.items():
        folder=td/f'{name}-valid-alternatives'; shutil.copytree(ROOT/'exam_prep/mocks'/name/'solutions',folder)
        for q,sql in answers.items(): (folder/f'Q{q:02}.sql').write_text(sql,encoding='utf-8')
        invoke(name,folder,True)
def main():
    for name in ('MOCK-A','MOCK-B'):
        snapshots=json.loads((ROOT/'exam_prep/mocks'/name/'expected.json').read_text(encoding='utf-8'))
        if len(snapshots)!=3 or any(len(v)!=16 for v in snapshots) or any(snapshots[0][q]==snapshots[1][q]==snapshots[2][q] for q in range(16)):
            raise AssertionError(f'{name}: every task must distinguish at least one semantic fixture state')
        invoke(name,ROOT/'exam_prep/mocks'/name/'solutions',True)
        if name=='MOCK-A':
            expected_base=[[11,40.0],[12,120.0],[13,40.0],[14,200.0],[15,60.0]]
            expected_alt=[[11,40.0],[11,15.0],[12,120.0],[13,40.0],[14,200.0],[15,60.0]]
            if snapshots[0][0]!=expected_base or snapshots[1][0]!=expected_alt:
                raise AssertionError('Mock A Q01 must match its independently derived two-column contract')
    name='MOCK-B'; base=ROOT/'exam_prep/mocks'/name
    with tempfile.TemporaryDirectory(prefix='aide-mock-grade-') as td:
        td=Path(td); work=td/'answers'; shutil.copytree(base/'solutions',work)
        (work/'Q02.sql').write_text('SELECT genre FROM books GROUP BY genre ORDER BY genre;',encoding='utf-8')
        invoke(name,work,True)
        (work/'Q02.sql').write_text("SELECT 'Fiction' AS genre ORDER BY genre;",encoding='utf-8')
        invoke(name,work,False)
        (work/'Q02.sql').write_text(' ',encoding='utf-8')
        invoke(name,work,False)
        (work/'Q02.sql').write_text('SELECT DISTINCT genre FROM books;',encoding='utf-8')
        result=invoke(name,work,False)
        if 'SQL score: 15/16 checks' not in result.stdout or sum(1 for line in result.stdout.splitlines() if line.startswith('Q') and (' PASS' in line or ' FAIL:' in line))!=16:
            raise AssertionError(f'grader did not report all 16 items: {result.stdout}')
        (work/'Q02.sql').write_text('SELECT DISTINCT genre FROM books -- ORDER BY genre',encoding='utf-8')
        result=invoke(name,work,False)
        if 'SQL score: 15/16 checks' not in result.stdout:
            raise AssertionError(f'comment-only ORDER BY was accepted: {result.stdout}')
        (work/'Q02.sql').write_text('SELECT genre FROM books GROUP BY genre;',encoding='utf-8')
        result=invoke(name,work,False)
        if 'Q02 FAIL: ValueError: task contract requires deterministic outer ordering' not in result.stdout:
            raise AssertionError(f'grouped query without required ordering was accepted: {result.stdout}')
        (work/'Q02.sql').write_text('SELECT DISTINCT "genre" FROM books ORDER /* comment */ BY\n "genre";',encoding='utf-8')
        invoke(name,work,True)
        answer_a=td/'mock-a-answers'; shutil.copytree(ROOT/'exam_prep/mocks/MOCK-A/solutions',answer_a)
        (answer_a/'Q01.sql').write_text('SELECT l.visit_id,l.units*s.price AS line_total FROM visit_lines l JOIN services s ON s.service_id=l.service_id ORDER BY l.visit_id,l.service_id;',encoding='utf-8')
        invoke('MOCK-A',answer_a,True)
        (answer_a/'Q01.sql').write_text('SELECT l.visit_id,l.units*s.price AS line_total FROM visit_lines l JOIN services s ON s.service_id=l.service_id ORDER BY l.visit_id+0,substr(s.service_id,1);',encoding='utf-8')
        invoke('MOCK-A',answer_a,True)
        (answer_a/'Q01.sql').write_text('SELECT l.visit_id,l.units*s.price AS line_total FROM visit_lines l JOIN services s ON s.service_id=l.service_id ORDER BY l.visit_id,l.service_id DESC;',encoding='utf-8')
        result=invoke('MOCK-A',answer_a,False)
        if 'SQL score: 15/16 checks' not in result.stdout:
            raise AssertionError(f'wrong secondary sort direction was accepted: {result.stdout}')
        for name,key,table,from_order,to_prefix in (
            ('MOCK-A','visit_id','visits','ORDER BY clinic,visit_day,visit_id;','ORDER BY clinic,visit_day,'),
            ('MOCK-B','loan_id','loans','ORDER BY branch,loan_day,loan_id;','ORDER BY branch,loan_day,'),
        ):
            base=ROOT/'exam_prep/mocks'/name
            q14_folder=td/f'{name}-q14-order-equivalents'; shutil.copytree(base/'solutions',q14_folder)
            reference=key_queries(base)[13]
            expressions=[f'+{key}',f'-{key} DESC',f'COALESCE({key},0)',f'CASE WHEN {key} IS NULL THEN 0 ELSE {key} END',f'CAST({key} AS INTEGER)','1']
            for expression in expressions:
                candidate=reference.replace(from_order,f'{to_prefix}{expression};')
                if candidate==reference: raise AssertionError(f'{name} Q14 outer ordering pattern changed')
                (q14_folder/'Q14.sql').write_text(candidate,encoding='utf-8')
                invoke(name,q14_folder,True)
            aliased=reference.replace(f'SELECT {key},',f'SELECT {key} AS row_key,').replace(from_order,'ORDER BY clinic,visit_day,row_key;' if name=='MOCK-A' else 'ORDER BY branch,loan_day,row_key;')
            if aliased==reference: raise AssertionError(f'{name} Q14 output-alias ordering pattern changed')
            (q14_folder/'Q14.sql').write_text(aliased,encoding='utf-8')
            invoke(name,q14_folder,True)
            cte_reference=f'WITH s AS (SELECT *,{key} AS tie_id FROM {table}) '+reference.replace(f'FROM {table} ORDER BY','FROM s ORDER BY')
            for cte_key in ('tie_id','s.tie_id','s.'+key):
                candidate=cte_reference.replace(from_order,f'{to_prefix}{cte_key};')
                if candidate==reference: raise AssertionError(f'{name} Q14 CTE tie-key ordering pattern changed')
                (q14_folder/'Q14.sql').write_text(candidate,encoding='utf-8')
                invoke(name,q14_folder,True)
            derived_reference=reference.replace(f'FROM {table} ORDER BY',f'FROM (SELECT *,{key} AS tie_id FROM {table}) AS s ORDER BY')
            for derived_key in ('tie_id','s.tie_id','s.'+key):
                candidate=derived_reference.replace(from_order,f'{to_prefix}{derived_key};')
                if candidate==reference: raise AssertionError(f'{name} Q14 derived-table tie-key ordering pattern changed')
                (q14_folder/'Q14.sql').write_text(candidate,encoding='utf-8')
                invoke(name,q14_folder,True)
        verify_valid_alternatives(td)
        mutation_count,known_count,contract_count=verify_mutation_matrix(td)
    data_mutations=mutation_count-contract_count
    print(f'PASS: 32 valid alternative answers; {data_mutations} result-distinguished mutants and {contract_count} deterministic-order contract mutants rejected, including {known_count}/7 known false positives; scoring and semantic ordering regressions')
if __name__=='__main__': main()
