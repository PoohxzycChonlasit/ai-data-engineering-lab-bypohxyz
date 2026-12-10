def _whole_int(value):
    """Accept an int or integer-form string; reject bools and fractional values."""
    if type(value) is int:
        return value
    if isinstance(value, str):
        return int(value.strip())
    raise TypeError("expected an integer or integer-form string")

def reconcile_inventory(records, expected_by_book):
    totals={}; seen=set()
    for row in records:
        try:
            book,branch=row['book_id'],row['branch']; copies=_whole_int(row['copies'])
        except (KeyError,TypeError,ValueError): continue
        key=(branch,book)
        if not book or not branch or copies<0 or key in seen: continue
        seen.add(key); totals[book]=totals.get(book,0)+copies
    keys=set(totals)|set(expected_by_book)
    mismatches=[(k,totals.get(k,0),expected_by_book.get(k,0)) for k in sorted(keys) if totals.get(k,0)!=expected_by_book.get(k,0)]
    return totals,mismatches
