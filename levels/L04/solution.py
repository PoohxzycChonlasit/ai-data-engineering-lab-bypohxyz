def clean(rows):
    valid=[]; rejected=[]; seen=set()
    for row in rows:
        try:
            key=row['line_id']; customer=row['customer']
            if not isinstance(key,str) or not key.strip() or not isinstance(customer,str) or not customer.strip() or key in seen:
                raise ValueError('key')
            q=int(row['quantity']); p=int(row['price'])
            if not isinstance(row['quantity'],(str,int)) or isinstance(row['quantity'],bool) or not isinstance(row['price'],(str,int)) or isinstance(row['price'],bool) or q<=0 or p<0:
                raise ValueError('amount')
        except (ValueError,TypeError,KeyError):
            rejected.append(dict(row)); continue
        seen.add(key); valid.append({**row,'quantity':q,'price':p})
    return valid,rejected
