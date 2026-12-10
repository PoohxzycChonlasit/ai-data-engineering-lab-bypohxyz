# Python 3 — quick reference

## Basic types and operators

`int`, `float`, `str`, `bool`, `None`; `=` กำหนดค่า, `==` เปรียบเทียบ. `/` ให้ผลหารแบบ float, `//` floor division, `%` remainder. ใช้ `and`, `or`, `not`.

```python
name = "Mali"
quantity, price = 3, 25
total = quantity * price
if total >= 50:
    label = "large"
else:
    label = "small"
```

## Collections

- list `[]`: ลำดับแก้ไขได้; tuple `()`: ลำดับคงที่.
- dict `{key: value}`: lookup ตาม key; set `{...}`: ค่าไม่ซ้ำ.
- index เริ่ม 0; `items[-1]` คือท้าย; slice `items[1:4]` ไม่รวมตำแหน่ง 4.
- `dict.get(key, default)` ปลอดภัยเมื่อ key อาจหาย; `set.add(x)` เพิ่มสมาชิก.

## Loop, function, comprehension

```python
def revenue(rows):
    totals = {}
    for row in rows:
        customer = row["customer"]
        amount = int(row["quantity"]) * float(row["price"])
        totals[customer] = totals.get(customer, 0) + amount
    return totals

paid_ids = [r["id"] for r in rows if r["status"] == "paid"]
```

อ่าน function contract ก่อน: argument, return shape, invalid/missing handling, ordering. `return` ส่งผลออกจาก function; `print` แค่แสดง. ใช้ `sorted(rows, key=lambda r: r["day"])`; dictionary/set ไม่รับประกันว่าเรียงตามโจทย์—sort ผลก่อนคืน.

Performance intuition: one pass with dict/set is usually O(n) time and O(k) memory for k groups; sorting n results is O(n log n). Prefer one pass over nested scans on large inputs. In timed tasks, first meet the contract and edge cases; avoid speculative micro-optimization.

## Grouping and validation

```python
groups = {}
for row in rows:
    key = row["region"]
    groups.setdefault(key, []).append(row)
```

ตรวจข้อมูลก่อนแปลง: key ขาด, string ว่าง, `None`, ตัวเลขเสีย, duplicate key, ค่าติดลบ และชนิดที่ไม่ตรง contract. `int(text)`/`float(text)` อาจยก `ValueError`, `TypeError` หรือ `OverflowError` กับค่าที่รับไม่ได้/ใหญ่เกินไป; จับเฉพาะกรณีที่ตั้งใจ skip/reject และทดสอบ `NaN`, Infinity, bool และเลขเศษส่วนตาม contract. อย่าใช้ `int(2.7)` กับจำนวนเต็ม เพราะมันตัดเศษเป็น 2 โดยไม่แจ้ง.

## CSV and date

```python
import csv
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
```

CSV ทุก field เริ่มเป็นข้อความ; parse ชนิดเองและบอกพฤติกรรมเมื่อข้อมูลไม่ถูกต้อง. วันที่ ISO parse ด้วย `datetime.date.fromisoformat(text)`; ลบวันได้เป็น `timedelta`.

## Programming-task checklist

1. อ่านชื่อ function และ signature; อย่าเปลี่ยนชื่อหรือรูปแบบ return.
2. เขียนตัวอย่าง input/output เล็กหนึ่งชุดก่อน.
3. จัดการ empty list, duplicate, missing/invalid, tie และ boundary.
4. สะสมผลด้วย dict/set; คืนชนิดข้อมูลตรง contract.
5. ทดสอบปกติ + edge case + input ที่เปลี่ยนค่า; อย่า hardcode ตัวอย่าง.
