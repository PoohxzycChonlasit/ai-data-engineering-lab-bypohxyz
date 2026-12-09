# L03 — Python collections and functions

## A · Understand
list เก็บหลายแถว, dict จับคู่ key/value; loop อ่านแต่ละแถว. get(key,0) ช่วยเริ่มสะสมเมื่อ key ยังไม่มี. ฟังก์ชันควร return ค่า ไม่ print แทนผลลัพธ์. Python ใช้ indentation แทนวงเล็บปีกกาแบบ JavaScript.

## B · Type Along
เปิด `example.py` พิมพ์ตามในไฟล์ notes.py ในบทนี้ (อย่าแก้ example); พิมพ์ 3 บรรทัด import/path bootstrap จาก example.py ด้วยเมื่อมี import common. รันจาก root `py -3.12 -B levels/L03/notes.py` หรือทดลอง `example.py`.

```python
rows = [{'customer':'X','quantity':2,'price':10},{'customer':'X','quantity':1,'price':5}]
totals = {}
for row in rows:
    key = row['customer']
    amount = row['quantity'] * row['price']
    totals[key] = totals.get(key,0) + amount
print(totals)
```

ผล {'X': 25}; แต่ละรอบเพิ่มยอดของลูกค้าคนนั้น. ตัวแปร totals เริ่มใหม่ทุกครั้งที่เรียกฟังก์ชัน.

## C · Predict and modify
เปลี่ยนราคาและเพิ่ม customer ใหม่; ทำนายผลก่อนรัน. เขียนอีกครั้งโดยไม่เปิด example.

## D · Guided practice / E · Independent
เขียน totals(rows) รับ list ของ dict ที่ quantity/price เป็น int คืน dict ยอดรวมตาม customer; empty → {}. ไม่เปลี่ยน input.
เปิด `exercise.py` แก้ TODO เท่านั้น. ลองเองก่อนอ่าน hints.md.

## F · Debug and check
`py -3.12 -B check.py L03`. หาก FAIL อ่านข้อผิดพลาด ตรวจชนิดข้อมูล, จำนวนแถว, key และ output contract. ห้ามแก้ test.py หรือ hardcode fixture. ไม่ต้องติดตั้ง package.

## G · Mastery
ผ่าน check แล้วเขียนอธิบาย input, processing, output, edge case หนึ่งกรณี และทำโจทย์ C โดยไม่ดูเฉลย. บันทึก progress.md. ทบทวนวันถัดไป.
