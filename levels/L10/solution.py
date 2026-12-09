from datetime import date
def mart(rows,as_of):
    cutoff=date.fromisoformat(as_of); groups={}
    for r in rows:
        day=date.fromisoformat(r['day'])
        if day>cutoff: continue
        c=r['customer']
        if c not in groups: groups[c]=[day,set(),0]
        g=groups[c]; g[0]=max(g[0],day); g[1].add(r['invoice']); g[2]+=r['quantity']*r['price']
    return [(c,(cutoff-g[0]).days,len(g[1]),g[2]) for c,g in sorted(groups.items())]
