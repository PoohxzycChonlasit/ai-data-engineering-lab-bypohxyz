def totals(rows):
    result={}
    for row in rows:
        key=row['customer']
        result[key]=result.get(key,0)+row['quantity']*row['price']
    return result
