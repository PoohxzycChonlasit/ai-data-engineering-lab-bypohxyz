# Integrated case: order revenue reconciliation

Use this synthetic question to connect SQL, Oracle/PostgreSQL dialect choices, JavaScript/Node, Python, pandas, and descriptive statistics. It is a reference walkthrough; edit/run exercises remain in the SQL bank, `exam_prep/js/starter.mjs`, and `exam_prep/python/starter.py`.

## Business question and contract

For each known customer, count distinct settled invoices and sum settled amount. Keep customers with no settled orders and report zero. Output one row per customer sorted by ID. `orders` may contain pending/refunded rows, repeated invoice lines, NULL/invalid amounts, or customers with no orders. Decide whether duplicate invoice rows are distinct purchases or line items before counting; here rows are order-level and invoice IDs are unique.

Synthetic input:

| customer | invoice | status | amount |
|---|---|---|---:|
| C1 | I1 | settled | 10 |
| C1 | I2 | settled | 20 |
| C2 | I3 | pending | 99 |
| C3 | — | — | — |

Expected: `C1 → (2,30)`, `C2 → (0,0)`, `C3 → (0,0)`.

## SQL mechanism

```sql
SELECT c.customer_id, COUNT(DISTINCT o.invoice) AS invoice_count,
       COALESCE(SUM(o.amount), 0) AS revenue
FROM customers c
LEFT JOIN orders o
  ON o.customer_id = c.customer_id AND o.status = 'settled'
GROUP BY c.customer_id
ORDER BY c.customer_id;
```

Place the status filter in `ON` to preserve customers with no settled row. If it goes in `WHERE`, unmatched NULL rows are removed. If order lines are joined, aggregate at the correct grain before summing order-level amounts.

## Same computation across the listed skills

- **Python 3.x:** loop over settled rows; `dict[customer]` stores count/revenue; `set` stores invoice IDs. Initialize known customers to preserve zeros; sort keys before returning.
- **JavaScript:** use `Map` for keyed groups and `Set` for distinct invoice IDs; convert amount with `Number`, check `Number.isFinite`, and filter status before recording the invoice. Return a sorted array.
- **Node.js:** await a parameterized database query, pass `['settled']` separately from SQL text, transform rows, and propagate errors with an Error `cause`; result wrappers vary by driver.
- **pandas:** filter settled rows, group with `nunique` and `sum`, then left `merge` onto all customers and `fillna(0)`. Check merge cardinality and dtypes.
- **Oracle/PostgreSQL:** core joins/grouping are shared; adapt row-limit, date, and string operators only as needed. This query has no vendor-specific row limit.
- **Data Science:** mean/median depends on which transactions are valid. A large invoice can pull the mean above the median; that summary alone does not establish cause or forecast.

## Predict, modify, debug

Predict how output changes when C2's order becomes settled, C1 has two lines for one invoice, or an amount is NULL. Check whether line-level records need `COUNT(DISTINCT invoice)` and whether revenue is line-level or order-level. Compare SQL E20/E37, the JavaScript challenge, Python P02/P05, pandas guide, and statistics reference. Run each guide's listed checker.
