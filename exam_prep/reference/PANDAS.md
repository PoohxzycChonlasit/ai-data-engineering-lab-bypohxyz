# pandas — quick reference (optional package)

> ใช้เป็นทางเลือกเรียนในเครื่องเท่านั้น ไลบรารีใน assessment ยังไม่ยืนยัน; เขียนวิธี standard library ได้ด้วย

```python
from io import StringIO
import pandas as pd
source = StringIO("""order_id,customer,status,amount
1,A,paid,10
2,A,paid,bad
2,A,paid,7
3,B,pending,20
4,B,paid,0
""")
df = pd.read_csv(source)
customers = pd.DataFrame({"customer": ["A", "B", "C"]})
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
clean = df.dropna(subset=["customer", "amount"]).drop_duplicates("order_id")
paid = clean.loc[clean["status"].eq("paid"), ["customer", "amount"]]
summary = (paid.groupby("customer", as_index=False)
           .agg(total=("amount", "sum"), count=("amount", "size")))
result = customers.merge(summary, on="customer", how="left", validate="one_to_one")
result[["total", "count"]] = result[["total", "count"]].fillna(0)
```

This complete example produces A = (17, 2), B = (0, 1), and C = (0, 0) for `(total, count)`. The invalid first row for order 2 is removed before deduplication, so the later valid duplicate is retained; the customer table preserves C even without a paid row.

- `read_csv`: load tabular CSV; inspect `df.shape`, `df.dtypes`, `df.head()`.
- `.loc[mask, columns]`: row/column selection. Use `&`, `|`, parentheses for multiple masks.
- `isna()`, `dropna`, `fillna`: missing-value handling. Empty string is not always NA.
- `drop_duplicates(subset=...)`: define the business key and which duplicate to keep.
- `groupby(...).agg(...)`: aggregation; `size` counts rows, `count` excludes missing values.
- `merge(left, right, on=..., how=...)`: join; `validate` checks expected key cardinality.
- `.sort_values([...])`: stable, explicit output order when needed.

Inspect join cardinality before aggregation. A one-to-many merge expands rows and may multiply totals. Reconcile row counts and sums before/after transformations. Prefer `.loc` and explicit copies/assignments to avoid ambiguous chained assignment.

Equivalent standard-library approach: `csv.DictReader`, loop over rows, `dict` keyed by group, `set` for distinct IDs, explicit parse/validation, then `sorted()`.

## NumPy basics (optional)

```python
import numpy as np
values = np.array([2.0, 4.0, np.nan])
average = np.nanmean(values)  # 3.0; ignore NaN explicitly
centered = values - average  # vectorized operation
```

An `ndarray` has a `shape` and usually one dtype; vector operations work element by element. `np.mean` propagates NaN; `np.nanmean` skips it. Check empty/all-missing arrays and division by zero. A Python list is not the same as a numeric NumPy array; `list + list` concatenates.
