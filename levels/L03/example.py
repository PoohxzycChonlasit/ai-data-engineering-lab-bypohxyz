from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
rows = [{'customer':'X','quantity':2,'price':10},{'customer':'X','quantity':1,'price':5}]
totals = {}
for row in rows:
    key = row['customer']
    amount = row['quantity'] * row['price']
    totals[key] = totals.get(key,0) + amount
print(totals)
