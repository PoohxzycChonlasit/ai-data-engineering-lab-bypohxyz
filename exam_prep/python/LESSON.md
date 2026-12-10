# Python programming: ทำโจทย์ข้อมูลด้วยตัวเอง

## P01: รวมยอดขาย

**ทำไม:** programming task รับข้อมูลและคืนผลที่ checker ตรวจได้. **Contract:** iterable ของ dict มี `customer`, `quantity`, `price`; customer ต้องไม่ว่างและ quantity/price ต้องเป็น `int` หรือ string รูปจำนวนเต็ม เช่น `'12'`. ปฏิเสธ bool, float และเศษส่วนเพื่อไม่ตัดทิ้งเงียบ ๆ; ข้ามแถวที่ key หาย/parse ไม่ได้/customer ว่าง; คืน `dict[str,int]` รวม quantity×price ต่อลูกค้า. แบบฝึกนี้ไม่รับราคาเศษสตางค์; ใช้ return ไม่ใช่ print.

```python
totals = {}
def whole_int(value):
    if type(value) is int:
        return value
    if isinstance(value, str):
        return int(value.strip())
    raise TypeError("expected an integer or integer-form string")

for row in rows:  # วนทีละ record
    try:
        customer = row["customer"]
        amount = whole_int(row["quantity"]) * whole_int(row["price"])
    except (KeyError, TypeError, ValueError):
        continue  # แถวนี้ขาด key หรือแปลงจำนวนเต็มไม่ได้
    if not customer:
        continue
    totals[customer] = totals.get(customer, 0) + amount  # สะสม
return totals
```

ตัวอย่าง A: 2×10 และ 1×5 → `{'A': 25}`. พิมพ์ตาม `type_along.py`, ทำนายก่อนรัน, เปลี่ยนราคา 10 เป็น 12 แล้วรันอีกครั้ง.

## P02: validate, deduplicate, aggregate

**Contract:** อ่าน order_id/customer/quantity/price; เก็บแถวแรกที่ valid ต่อ id; quantity > 0, price ≥ 0, key ไม่ว่าง; integer fields ต้องเป็น `int` หรือ integer-form string (ไม่รับ bool/float); reject invalid/duplicate; คืน `(dict customer->revenue, reject_count)`. ใช้ `seen=set()`; ครอบการ parse ด้วย `try/except (KeyError, TypeError, ValueError)`. ตัวอย่าง order เดียวกัน 2×5 และ 9×9 → เก็บ 10, reject 1.

## P03: reconcile

**Contract:** รวมยอด actual แล้วเทียบ expected; คืน sorted tuples `(customer, actual, expected)` เฉพาะค่าที่ไม่ตรง; key ที่ไม่มีถือเป็นศูนย์. ใช้ union ของ keys ทั้งสอง dict เพื่อไม่ทำรายการหาย. ทดสอบ input ว่างและ mismatch ฝั่งใดฝั่งหนึ่ง.

## P04: debug invalid rows

**Contract:** รับ `{id, customer, amount}`; เก็บ id แรกที่ valid; amount เป็น int หรือ integer-form string และ >0, id/customer ไม่ว่าง; reject bool/float/เศษส่วน; คืน `(clean_list, reasons)` ตาม input order. ทำนายเหตุผลของ empty id, duplicate, `'bad'`, zero ก่อนรัน. จับเฉพาะ errors ที่คาดหมาย.

## Run / check

`py -3.12 -B exam_prep/python/type_along.py`  
`py -3.12 -B exam_prep/python/check.py exam_prep/python/starter.py`  
`py -3.12 -B exam_prep/python/check.py exam_prep/python/solutions.py`  
ทำ P05 แบบจับเวลาแยก; ลองเปลี่ยน input เป็น empty rows/duplicate key แล้วตรวจซ้ำ.
