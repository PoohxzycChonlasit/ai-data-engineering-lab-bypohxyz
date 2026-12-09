from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
records=[{'customer':'X','amount':9},{'customer':'X','amount':2}]
def summarize(records):
    out={}
    for row in records:
        out[row['customer']]=out.get(row['customer'],0)+row['amount']
    return out
print(summarize(records)==summarize(records))
