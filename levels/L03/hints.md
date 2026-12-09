# คำใบ้แบบไล่ระดับ (Progressive Hints — L03)

## โจทย์ที่ 1: `revenue_by_customer(rows)`
- **Hint 1**: สร้าง `totals = {}` แล้ววนลูป `for r in rows:`
- **Hint 2**: แปลงค่าด้วย `int(r["quantity"]) * int(r["price"])`
- **Hint 3**: ใช้ `totals[c] = totals.get(c, 0) + amount`

## โจทย์ที่ 2: `distinct_invoice_count(rows)`
- **Hint 1**: สร้าง `seen = {}` เพื่อเก็บ `set` ของ `invoice` ต่อลูกค้า
- **Hint 2**: ใช้ `seen.setdefault(r["customer"], set()).add(r["invoice"])`
- **Hint 3**: คืน `{c: len(invs) for c, invs in seen.items()}`
