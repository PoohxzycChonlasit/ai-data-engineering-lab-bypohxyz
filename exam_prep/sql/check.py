"""Compare a submitted query to reference behavior on stored and adversarial fixtures."""
from pathlib import Path
import json, sqlite3, sys
from bank import TASKS, SCHEMA
ROOT=Path(__file__).resolve().parent
EXPECTED=json.loads((ROOT/'expected.json').read_text(encoding='utf-8'))
def fixture(variant):
    db=sqlite3.connect(':memory:'); db.executescript(SCHEMA)
    if variant:
        db.execute('PRAGMA foreign_keys=OFF')
        db.execute('UPDATE orders SET amount=amount+17 WHERE order_id=101')
        db.execute("INSERT INTO orders VALUES (198,'C1','S1','2026-12-02',400,'paid')")
        db.execute("INSERT INTO orders VALUES (195,'C7','S4','2026-12-02',25,'paid')")
        db.execute("INSERT INTO orders VALUES (199,'C5','S3','2026-12-06',37,'refunded')")
        db.execute("INSERT INTO orders VALUES (197,'C999','S9','2026-12-06',1,'pending')")
        db.execute("UPDATE customers SET commission=11 WHERE customer_id='C1'")
        db.execute("INSERT INTO customers VALUES ('C6','West','zoe@example.test',NULL)")
        db.execute("INSERT INTO customers VALUES ('C7','West','new@example.test',3)")
        db.execute("UPDATE customers SET email='alice+changed@example.test' WHERE customer_id='C1'")
        db.execute("UPDATE items SET quantity=quantity+1 WHERE order_id=101 AND product_id='A1'")
        db.execute("INSERT INTO products VALUES ('A0','Mug Mini','Home')")
        db.execute("INSERT INTO products VALUES ('D1','Mug','Home')")
        db.execute("INSERT INTO products VALUES ('E1','Unused','Misc')")
        db.execute("INSERT INTO orders VALUES (196,'C5','S4','2026-12-06',25,'paid')")
        db.execute("INSERT INTO items VALUES (101,'A0',1,9)")
        db.execute("INSERT INTO items VALUES (107,'D1',3,7)")
        db.execute("INSERT INTO items VALUES (196,'D1',1,25)")
    return db
def rows(db,sql):
    cur=db.execute(sql)
    if cur.description is None: raise ValueError('query must return rows')
    return cur.fetchall()
def outer_order_terms(sql):
    """Read top-level ORDER BY terms without counting text inside comments or strings."""
    tokens=[]; i=0; depth=0
    while i<len(sql):
        ch=sql[i]
        if ch.isspace(): i+=1; continue
        if sql.startswith('--',i):
            end=sql.find('\n',i+2); i=len(sql) if end<0 else end+1; continue
        if sql.startswith('/*',i):
            i+=2; comments=1
            while i<len(sql) and comments:
                if sql.startswith('/*',i): comments+=1; i+=2
                elif sql.startswith('*/',i): comments-=1; i+=2
                else: i+=1
            continue
        if ch in "'\"`[":
            close=']' if ch=='[' else ch
            kind='literal' if ch=="'" else 'identifier'
            i+=1; value=[]
            while i<len(sql):
                if sql[i]=='\\' and ch!="[" and i+1<len(sql): value.append(sql[i+1]); i+=2; continue
                if sql[i]==close:
                    if i+1<len(sql) and sql[i+1]==close: value.append(close); i+=2; continue
                    i+=1; break
                value.append(sql[i]); i+=1
            tokens.append((kind,''.join(value),depth)); continue
        if ch=='(': tokens.append(('symbol',ch,depth)); depth+=1; i+=1; continue
        if ch==')': depth=max(0,depth-1); tokens.append(('symbol',ch,depth)); i+=1; continue
        if ch.isalpha() or ch in '_$':
            start=i; i+=1
            while i<len(sql) and (sql[i].isalnum() or sql[i] in '_$#'): i+=1
            tokens.append(('word',sql[start:i].casefold(),depth)); continue
        if ch.isdigit():
            start=i; i+=1
            while i<len(sql) and (sql[i].isdigit() or sql[i]=='.'): i+=1
            tokens.append(('number',sql[start:i],depth)); continue
        tokens.append(('symbol',ch,depth)); i+=1

    start=None
    for index,token in enumerate(tokens[:-1]):
        following=tokens[index+1]
        if token[0]=='word' and token[1]=='order' and token[2]==0 and following[0]=='word' and following[1]=='by' and following[2]==0:
            start=index+2; break
    if start is None: return []
    terms=[]; current=[]
    for token in tokens[start:]:
        kind,value,term_depth=token
        if term_depth==0 and kind=='symbol' and value==';': break
        if term_depth==0 and kind=='word' and value in {'limit','offset','fetch','for'}: break
        if term_depth==0 and kind=='symbol' and value==',':
            if current: terms.append(current)
            current=[]
        else: current.append(token)
    if current: terms.append(current)
    normalized=[]
    for term in terms:
        if len(term)>=2 and term[-2][0]=='word' and term[-2][1]=='nulls' and term[-1][0]=='word' and term[-1][1] in {'first','last'}:
            term=term[:-2]
        if term and term[-1][0]=='word' and term[-1][1] in {'asc','desc'}: term=term[:-1]
        normalized.append(tuple((kind, value.casefold() if kind=='identifier' else value) for kind,value,_ in term))
    return normalized

def reverse_storage_fixture(variant):
    source=fixture(variant); db=sqlite3.connect(':memory:')
    tables=[r[0] for r in source.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
    for table in tables:
        quoted='"'+table.replace('"','""')+'"'
        info=source.execute(f'PRAGMA table_info({quoted})').fetchall()
        columns=[r[1] for r in info]
        definitions=', '.join('"'+r[1].replace('"','""')+'" '+(r[2] or '') for r in info)
        db.execute(f'CREATE TABLE {quoted} ({definitions})')
        rows=source.execute(f'SELECT * FROM {quoted} ORDER BY rowid DESC').fetchall()
        marks=','.join('?' for _ in columns)
        db.executemany(f'INSERT INTO {quoted} VALUES ({marks})',rows)
    source.close()
    return db
def main():
    if len(sys.argv)!=3: print('Usage: py -3.12 -B exam_prep/sql/check.py SQL-E01 path/to/query.sql'); return 2
    target=Path(sys.argv[1]).name
    num=target.removeprefix('SQL-E')
    task=next((t for t in TASKS if t[0]==num),None)
    if task is None: print('FAIL: unknown task'); return 2
    candidate=Path(sys.argv[2]).read_text(encoding='utf-8').strip()
    if not candidate or 'TODO' in candidate or '____' in candidate: print('FAIL: blank/incomplete submission'); return 1
    reference=next(t[5] for t in TASKS if t[0]==num)
    reference=next(t[5] for t in TASKS if t[0]==num)
    for variant in (0,1,2):
        db=reverse_storage_fixture(1) if variant==2 else fixture(variant)
        try:
            expected=[tuple(r) for r in EXPECTED[target][variant]] if variant<2 else rows(db,reference)
            actual=rows(db,candidate)
            ref_order=outer_order_terms(reference); cand_order=outer_order_terms(candidate)
            if len(cand_order)<len(ref_order):
                print(f'FAIL fixture {variant+1}: deterministic ORDER BY tie-breaker is missing'); return 1
            if len(cand_order)>=len(ref_order) and len(set(cand_order))<len(ref_order):
                print(f'FAIL fixture {variant+1}: ORDER BY repeats a key instead of adding a tie-breaker'); return 1
            if not ref_order: expected=sorted(expected,key=repr); actual=sorted(actual,key=repr)
            if actual!=expected: print(f'FAIL fixture {variant+1}: output differs'); return 1
        except Exception as exc: print(f'FAIL fixture {variant+1}: {type(exc).__name__}: {exc}'); return 1
        finally: db.close()
    print('PASS: two stored fixtures and reversed-row-order fixture match')
    return 0
if __name__=='__main__': raise SystemExit(main())
