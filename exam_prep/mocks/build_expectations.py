"""Create output snapshots from independently authored alternatives."""
from pathlib import Path
import json

from check_sql import fixture, key_queries, outer_order_terms
from verify import VALID_ALTERNATIVES

ROOT=Path(__file__).resolve().parent

def main():
    for name in ('MOCK-A','MOCK-B'):
        base=ROOT/name
        keys=key_queries(base)
        alternatives=VALID_ALTERNATIVES[name]
        if set(alternatives)!=set(range(1,17)):
            raise AssertionError(f'{name}: expected one independent query per question')
        gold=[]
        for variant in (0,1,2):
            db=fixture(base,variant)
            try:
                key_results=[db.execute(query).fetchall() for query in keys]
                independent=[db.execute(alternatives[q]).fetchall() for q in range(1,17)]
                for q,(key_rows,alternative_rows) in enumerate(zip(key_results,independent),1):
                    ordered=bool(outer_order_terms(keys[q-1]))
                    if not ordered:
                        key_rows=sorted(key_rows,key=repr)
                        alternative_rows=sorted(alternative_rows,key=repr)
                    if key_rows!=alternative_rows:
                        raise AssertionError(f'{name} Q{q:02} independent alternative disagrees on fixture {variant+1}')
                gold.append(independent)
            finally:
                db.close()
        (base/'expected.json').write_text(json.dumps(gold,ensure_ascii=False,indent=2),encoding='utf-8')
        print(name,'saved three 16-query output fixtures from independent alternatives; all 48 outputs cross-check against the key')

if __name__=='__main__':
    main()
