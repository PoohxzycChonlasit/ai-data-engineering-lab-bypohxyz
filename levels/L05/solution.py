def batch(rows):
    by={}
    for r in rows:
        c=r['customer']; by[c]=by.get(c,0)+r['quantity']*r['price']
    return {'rows':len(rows),'total':sum(by.values()),'by_customer':by}
