from datetime import date
from math import isfinite

def clinic_summary(rows, as_of):
    cutoff=date.fromisoformat(as_of)
    groups={}; seen=set()
    for row in rows:
        try:
            key=row['visit_id']; visitor=row['visitor_id']; day=date.fromisoformat(row['visit_day']); raw_fee=row['fee']; status=row['status']
            if isinstance(raw_fee,bool): continue
            fee=float(raw_fee)
        except (KeyError,TypeError,ValueError,OverflowError):
            continue
        if not isfinite(fee) or fee<0 or status!='done' or key in seen: continue
        seen.add(key)
        clinic=row.get('clinic') or 'unknown'
        g=groups.setdefault(clinic,{'clinic':clinic,'visit_count':0,'revenue':0,'_visitors':set(),'_latest':None})
        g['visit_count']+=1; g['revenue']+=fee; g['_visitors'].add(visitor)
        if g['_latest'] is None or day>g['_latest']: g['_latest']=day
    result=[]
    for g in groups.values():
        latest=g.pop('_latest'); people=g.pop('_visitors')
        g['unique_visitors']=len(people); g['days_since_latest']=(cutoff-latest).days
        result.append(g)
    return sorted(result,key=lambda x:x['clinic'])
