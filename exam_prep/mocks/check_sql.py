"""Compare a folder of Q01.sql..Q16.sql answers with mock reference behavior."""
from pathlib import Path
import sqlite3,sys,re
import json

def outer_order_terms(sql,with_direction=False):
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
        direction='asc'
        if term and term[-1][0]=='word' and term[-1][1] in {'asc','desc'}:
            direction=term[-1][1]; term=term[:-1]
        parsed=tuple((kind,value.casefold() if kind=='identifier' else value) for kind,value,_ in term)
        normalized.append((parsed,direction) if with_direction else parsed)
    return normalized

TIE_ORDER_SPEC={
    ('MOCK-A',14):('visit_id','visits',('clinic','visit_day')),
    ('MOCK-B',14):('loan_id','loans',('branch','loan_day')),
}
REQUIRED_TIE_KEYS={identity:spec[0] for identity,spec in TIE_ORDER_SPEC.items()}

def has_outer_tie_key(db,sql,spec,first_output_name=None):
    """Check that some explicit outer sort term uniquely breaks contract ties.

    Each candidate term is evaluated by SQLite on the fixture rows. It must
    produce distinct sort values within every group tied on the preceding
    contract keys, and its declared direction must order them like the row key.
    This admits equivalent expressions while rejecting constants and unrelated
    grouping columns that happen to inherit a useful physical scan order.
    """
    key,table,prefix=spec
    source_columns={row[1].casefold() for row in db.execute(f'PRAGMA table_info("{table}")')}
    clean=re.sub(r'(?m)--[^\r\n]*|/\*.*?\*/',' ',sql,flags=re.S)
    clean=re.sub(r"'(?:''|[^'])*'", "''", clean)
    ident=r'(?:"(?:""|[^"])*"|`[^`]*`|\[[^\]]*\]|[A-Za-z_]\w*)'

    def unquote(value):
        if value.startswith('"') and value.endswith('"'): return value[1:-1].replace('""','"').casefold()
        if value.startswith('`') and value.endswith('`'): return value[1:-1].casefold()
        if value.startswith('[') and value.endswith(']'): return value[1:-1].casefold()
        return value.casefold()

    source_relations=set(); base_aliases={table.casefold()}
    stopwords={'as','where','group','order','having','join','left','right','inner','outer','cross','on','using','limit','offset','union','except','intersect'}
    relation_re=re.compile(rf'(?i)\b(?:FROM|JOIN)\s+((?:{ident}\s*\.\s*)?{ident})(?:\s+(?:AS\s+)?({ident}))?')
    cte_outputs={}

    def projection_outputs(query):
        match=re.search(rf'(?is)\bSELECT\s+(.*?)\s+FROM\s+(?:{ident}\s*\.\s*)?{re.escape(table)}\b',query)
        if not match: return {}
        projection=match.group(1); outputs={}
        if re.search(r'(?:^|,)\s*\*\s*(?:,|$)',projection):
            outputs.update({column:column for column in source_columns})
        for column in source_columns:
            projection_item=re.compile(rf'(?i)(?:^|,)\s*(?:{ident}\s*\.\s*)?{re.escape(column)}\b(?:\s+AS\s+({ident}))?\s*(?=,|$)')
            for item in projection_item.finditer(projection):
                alias=unquote(item.group(1)) if item.group(1) else column
                outputs[alias]=column
        return outputs

    cte_re=re.compile(rf'(?is)\b({ident})\s+AS\s*\(\s*SELECT\b')
    for match in cte_re.finditer(clean):
        cte_name=unquote(match.group(1)); start=match.end(); depth=1; i=start; quote=None
        while i<len(clean) and depth:
            ch=clean[i]
            if quote:
                if ch==quote:
                    if i+1<len(clean) and clean[i+1]==quote: i+=2; continue
                    quote=None
            elif ch in "'\"`": quote=ch
            elif ch=='[': quote=']'
            elif ch=='(': depth+=1
            elif ch==')': depth-=1
            i+=1
        if depth==0:
            cte_outputs[cte_name]=projection_outputs('SELECT '+clean[start:i-1])

    # Resolve named derived tables too: FROM (SELECT ... FROM visits) AS s.
    derived_re=re.compile(r'(?i)\b(?:FROM|JOIN)\s*\(')
    for match in derived_re.finditer(clean):
        opening=clean.find('(',match.start(),match.end()); depth=1; i=opening+1; quote=None
        while i<len(clean) and depth:
            ch=clean[i]
            if quote:
                if ch==quote:
                    if i+1<len(clean) and clean[i+1]==quote: i+=2; continue
                    quote=None
            elif ch in "'\"`": quote=ch
            elif ch=='[': quote=']'
            elif ch=='(': depth+=1
            elif ch==')': depth-=1
            i+=1
        if depth: continue
        alias_match=re.match(rf'\s+(?:AS\s+)?({ident})',clean[i:],re.I)
        if not alias_match: continue
        alias=unquote(alias_match.group(1))
        if alias in stopwords: continue
        cte_outputs[alias]=projection_outputs(clean[opening+1:i-1])
        source_relations.add(alias)

    for match in relation_re.finditer(clean):
        relation=unquote(re.sub(r'\s*\.\s*','.',match.group(1)).split('.')[-1])
        source_relations.add(relation)
        alias=unquote(match.group(2)) if match.group(2) else None
        if alias and alias not in stopwords:
            source_relations.add(alias)
            if relation==table.casefold(): base_aliases.add(alias)
            elif relation in cte_outputs: cte_outputs[alias]=cte_outputs[relation]

    def render(term):
        values=[(kind,value.casefold() if kind=='identifier' else value) for kind,value in term]
        if len(values)==1 and values[0][0]=='number' and values[0][1].isdigit() and int(values[0][1])==1:
            return f'"{key}"'
        output_alias=first_output_name.casefold() if first_output_name else None
        cooked=[]; i=0
        while i<len(values):
            kind,value=values[i]
            if kind in {'word','identifier'} and i+1<len(values) and values[i+1]==('symbol','.'):
                j=i+2
                while j+1<len(values) and values[j+1]==('symbol','.'): j+=2
                if j>=len(values) or values[j][0] not in {'word','identifier'}: return None
                column=values[j][1].casefold()
                qualifier=values[j-2][1].casefold() if j>=2 and values[j-1]==('symbol','.') else value.casefold()
                if qualifier in base_aliases:
                    cooked.append(values[j])
                elif qualifier in cte_outputs:
                    mapped=cte_outputs[qualifier].get(column)
                    if mapped is None: return None
                    cooked.append(('word',mapped))
                else: return None
                i=j+1; continue
            if kind in {'word','identifier'} and output_alias and value.casefold()==output_alias and (value.casefold() not in source_columns or len(values)==1):
                cooked.append(('word',key))
            elif kind in {'word','identifier'}:
                visible_alias=next((outputs[value.casefold()] for relation,outputs in cte_outputs.items() if relation in source_relations and value.casefold() in outputs),None)
                if visible_alias==key: cooked.append(('word',key))
                else: cooked.append((kind,value))
            else: cooked.append((kind,value))
            i+=1

        pieces=[]; previous=None
        for kind,value in cooked:
            if kind=='identifier': piece='"'+value.replace('"','""')+'"'
            elif kind=='literal': piece="'"+value.replace("'","''")+"'"
            else: piece=value
            wordlike=kind in {'word','identifier','number','literal'}
            if pieces and previous and previous[0] in {'word','identifier','number','literal'} and wordlike:
                pieces.append(' ')
            pieces.append(piece); previous=(kind,value)
        return ''.join(pieces)

    try:
        tied_groups=db.execute(
            f'SELECT {",".join(prefix)},COUNT(*) FROM "{table}" '
            f'GROUP BY {",".join(prefix)} HAVING COUNT(*)>1'
        ).fetchall()
        if not tied_groups: return False
        where=' AND '.join(f'"{column}" IS ?' for column in prefix)
        for term,direction in outer_order_terms(sql,with_direction=True):
            expression=render(term)
            if not expression: continue
            valid=True
            for group in tied_groups:
                values=group[:len(prefix)]
                total,distinct=db.execute(
                    f'SELECT COUNT(*),COUNT(DISTINCT ({expression})) FROM "{table}" WHERE {where}',values
                ).fetchone()
                if total<2 or distinct!=total:
                    valid=False; break
                by_expression=db.execute(
                    f'SELECT "{key}" FROM "{table}" WHERE {where} ORDER BY ({expression}) {direction.upper()}',values
                ).fetchall()
                by_key=db.execute(
                    f'SELECT "{key}" FROM "{table}" WHERE {where} ORDER BY "{key}" ASC',values
                ).fetchall()
                if by_expression!=by_key:
                    valid=False; break
            if valid: return True
    except sqlite3.Error:
        return False
    return False

def key_queries(base):
    queries=[]; acc=''
    for line in (base/'solutions.sql').read_text(encoding='utf-8').splitlines():
        if line.startswith('-- Q'):
            if acc.strip(): queries.append(acc.strip())
            acc=''
        else: acc+=line+'\n'
    if acc.strip(): queries.append(acc.strip())
    if len(queries)!=16: raise ValueError(f'{base.name} must contain 16 SQL answer queries')
    return queries

def fixture(base,variant=0):
    """Build public, stress, empty-fact, or index-order diagnostic fixtures."""
    schema=(base/'schema.sql').read_text(encoding='utf-8')
    if variant==3:
        if base.name!='MOCK-A': raise ValueError('index-order diagnostic is defined only for MOCK-A')
        primary='PRIMARY KEY(visit_id,service_id)'
        if schema.count(primary)!=1: raise ValueError('unexpected MOCK-A visit_lines primary key declaration')
        schema=schema.replace(primary,'PRIMARY KEY(visit_id,service_id DESC)',1)
        variant=1
    db=sqlite3.connect(':memory:'); db.executescript(schema)
    if variant==0: return db
    if variant==1 and base.name=='MOCK-A':
        db.execute("INSERT INTO visitors VALUES('V5','West','2026-05-01')")
        db.execute("INSERT INTO visitors VALUES('V6','East','2026-05-01')")
        db.executemany('INSERT INTO visits VALUES(?,?,?,?,?,?)',[
            (16,'V5','C3','2026-12-06',100,'done'),
            (17,'V2','C1','2026-12-02',150,'done'),
            (18,'V5','X2','2026-12-02',130,'done'),
            (19,'V5','XC1','2026-12-05',140,'open'),
            (20,'V2','C1','2026-12-04',200,'cancelled'),
            (21,'V5','XC1','2026-12-06',60,'done'),
            (22,'V5','C4','2026-12-05',130,'done'),
            (23,'V5','C4','2026-12-05',None,'done'),
            (24,'V1','C1',None,None,'open'),
            (25,'V5','c9','2026-12-02',None,'done'),
        ])
        db.execute("INSERT INTO services VALUES('S4','Screening',15)")
        db.execute("INSERT INTO services VALUES('S5','Unused',25)")
        db.execute("INSERT INTO visit_lines VALUES(11,'S4',1)")
        return db
    if variant==1 and base.name=='MOCK-B':
        db.executemany('INSERT INTO members VALUES(?,?,?)',[
            ('M5','Basic','2026-05-01'),('M6','Gold','2026-05-01'),('M7','Bronze','2026-05-01')
        ])
        db.executemany('INSERT INTO loans VALUES(?,?,?,?,?,?)',[
            (26,'M5','B3','2026-12-06',2,'open'),
            (27,'M5','B3','2026-12-02',3,'closed'),
            (28,'M2','B1','2026-12-02',2,'late'),
            (29,'M2','B1','2026-12-04',8,'closed'),
            (31,'M6','B4','2026-12-31',0,'late'),
            (32,'M6','B4','2026-12-31',1,'open'),
            (33,None,'B4','2026-12-31',1,None),
            (34,'M1','B1',None,5,'open'),
            (35,'M6','B4','2026-12-30',None,'open'),
            (37,None,'B4','2026-12-29',1,'closed'),
            (38,None,'B4','2026-12-30',1,'late'),
        ])
        db.execute("INSERT INTO books VALUES('BK4','River Returns','Mystery')")
        db.execute("INSERT INTO books VALUES('BK5','Wide River','Drama')")
        db.execute("INSERT INTO books VALUES('BK6','Unlabeled',NULL)")
        db.execute("INSERT INTO loan_books VALUES(26,'BK4',4)")
        db.execute("INSERT INTO loan_books VALUES(35,'BK6',4)")
        return db
    if variant==2:
        # Keep the checked-in schema while exercising empty fact tables and zero relationships.
        if base.name=='MOCK-A':
            db.execute('DELETE FROM visit_lines'); db.execute('DELETE FROM visits')
            db.execute('DELETE FROM visitors'); db.execute('DELETE FROM services')
            db.execute("INSERT INTO visitors VALUES('V0',NULL,'2026-01-01')")
            db.execute("INSERT INTO services VALUES('S0','No Usage',10)")
        elif base.name=='MOCK-B':
            db.execute('DELETE FROM loan_books'); db.execute('DELETE FROM loans')
            db.execute('DELETE FROM books'); db.execute('DELETE FROM members')
            db.execute("INSERT INTO members VALUES('M0','Gold','2026-01-01')")
            db.execute("INSERT INTO books VALUES('BK0','Empty Shelf','No Loans')")
        else:
            raise ValueError(f'unknown mock fixture: {base.name}')
        return db
    raise ValueError(f'unknown {base.name} fixture variant {variant}')

def run(base,submission):
    import re
    queries=key_queries(base)
    expected_fixtures=json.loads((base/'expected.json').read_text(encoding='utf-8'))
    passed=0
    for n,reference in enumerate(queries,1):
        failure=None
        try:
            candidate=(submission/f'Q{n:02}.sql').read_text(encoding='utf-8').strip()
            if not candidate or '____' in candidate or 'TODO' in candidate:
                raise ValueError('blank or incomplete gap')
            ref_order=outer_order_terms(reference)
            if ref_order and not outer_order_terms(candidate):
                raise ValueError('task contract requires deterministic outer ordering')
            tie_spec=TIE_ORDER_SPEC.get((base.name,n))
            checks=[(0,False),(1,False),(2,False),(1,True)]
            if base.name=='MOCK-A': checks.append((3,False))
            for variant,reverse_unordered in checks:
                db=fixture(base,variant)
                try:
                    if reverse_unordered: db.execute('PRAGMA reverse_unordered_selects=ON')
                    expected_variant=1 if variant==3 else variant
                    expected=[tuple(row) for row in expected_fixtures[expected_variant][n-1]]
                    cursor=db.execute(candidate)
                    actual=cursor.fetchall()
                    if variant==0 and tie_spec and not has_outer_tie_key(db,candidate,tie_spec,cursor.description[0][0]):
                        raise ValueError(f'task contract requires outer ordering by tie-break key {tie_spec[0]}')
                    if not ref_order:
                        expected.sort(key=repr); actual.sort(key=repr)
                    if expected!=actual:
                        raise AssertionError(f'fixture {variant+1}: result mismatch')
                finally:
                    db.close()
        except Exception as exc:
            failure=f'{type(exc).__name__}: {exc}'
        if failure:
            print(f'Q{n:02} FAIL: {failure}')
        else:
            passed+=1
            print(f'Q{n:02} PASS')
    print(f'SQL score: {passed}/16 checks')
    if passed!=16: raise SystemExit(1)
    print(f'PASS: {base.name} SQL 16/16 across public, semantic-stress, empty-fact, and reversed-unordered checks')

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    if len(sys.argv)!=3: raise SystemExit('Usage: py -3.12 -B exam_prep/mocks/check_sql.py MOCK-A path/to/answers')
    name=Path(sys.argv[1]).name
    if name not in {'MOCK-A','MOCK-B'}: raise SystemExit('Unknown mock')
    run(root/name,Path(sys.argv[2]).resolve())
